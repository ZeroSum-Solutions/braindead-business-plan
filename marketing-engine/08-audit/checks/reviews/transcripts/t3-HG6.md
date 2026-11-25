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
session id: 01a1f8be-b6d2-7300-aad9-9752b885a108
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
I’ll read HG6, its rubric row and framework dependencies through the masking reader, then check any potential defects against the tracked findings.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'zs-agent-business|marketing.engine|HG6' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 20ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HG-6|HG 6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 25ms:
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

 succeeded in 23ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 56ms:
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
    20  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    21  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    22  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    23  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    24  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    25  
    26  
    27  def _num(x):
    28      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    29  
    30  
    31  def _grab(ctx, src, t, png):
    32      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    33      return c.ok and png.is_file() and png.stat().st_size > 0
    34  
    35  
    36  def _source(ctx, pack, man):
    37      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    38      if len(inputs) != 1 or not inputs[0].get("path"):
    39          raise ValueError("one hashed source-footage input is required")
    40      sp = inputs[0]
    41      path = Path(os.path.abspath(pack / sp["path"]))
    42      src = path.resolve()
    43      sha = ctx.sha(src)
    44      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    45          raise ValueError("source footage is missing, outside the engine or changed")
    46      doc = ctx.json(src.parent / "source.json", {}) or {}
    47      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    48          raise ValueError("source.json path and hash must identify the verified source-footage input")
    49      master = doc.get("audio_master")
    50      if master is not None:
    51          if not isinstance(master, dict) or not master.get("file"):
    52              raise ValueError("invalid synthetic master record")
    53          msha = ctx.sha(src.parent / master["file"])
    54          if not msha or msha != master.get("sha256"):
    55              raise ValueError("synthetic master missing or changed")
    56      return src, doc
    57  
    58  
    59  def _ff(ctx, args):
    60      argv = []
    61      for arg in map(str, args):
    62          if arg == "-i":
    63              argv += ["-protocol_whitelist", "file,pipe"]
    64          argv.append(arg)
    65      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    66      if not c.ok:
    67          raise ValueError("audio replay or decode failed")
    68      return c.out
    69  
    70  
    71  def same_audio(ctx, expected, final):
    72      hashes, formats = [], []
    73      for path in (expected, final):
    74          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    75          if len(streams) != 1:
    76              raise ValueError("exactly one verified audio stream is required")
    77          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    78          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    79          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    80          if h is None:
    81              raise ValueError("no decoded audio hash")
    82          hashes.append(h.group(1))
    83      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    84          raise ValueError("delivered audio differs from the independently replayed source and edit")
    85  
    86  
    87  def recorded_phone(ctx, pack, man, rights):
    88      try:
    89          _, doc = _source(ctx, pack, man)
    90      except (ValueError, OSError, TypeError):
    91          return False
    92      consent = doc.get("consent_source")
    93      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
    94              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
    95              and rights.get("source") == "team member phone footage"
    96              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
    97  
    98  
    99  def delivered_audio(ctx, src, pack, man, report, tmp):
   100      from cut import ingest, render
   101      tmp.mkdir(parents=True, exist_ok=True)
   102      edlpath = pack / "edl.json"
   103      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   104      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   105          raise ValueError("EDL missing or changed since the manifest")
   106      edl = ctx.json(edlpath, {}) or {}
   107      segments, at = edl.get("segments"), 0.
   108      if not isinstance(segments, list) or not segments:
   109          raise ValueError("no source cuts")
   110      for sg in segments:
   111          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   112          end = sg.get("audio_until", stop)
   113          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   114                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   115              raise ValueError("invalid source cut times")
   116          at = out_out
   117      ln = report.get("loudnorm") or {}
   118      tp = ln.get("target_tp")
   119      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   120          raise ValueError("invalid loudnorm targets")
   121      pr = checklib.probe(ctx, src)
   122      if not pr or not checklib.audio_stream(pr):
   123          raise ValueError("source has no decodable audio")
   124      audio = src
   125      if not ingest._video_ok(pr):
   126          audio = tmp / "ingest.m4a"
   127          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   128      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   129      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   130      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   131      render.loudnorm(cut, norm, tp=tp)
   132      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   133      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   134      same_audio(ctx, expected, final)
   135      return audio
   136  
   137  
   138  def owner(ctx, path):
   139      base = ctx.path(O)
   140      for pack in path.parents:
   141          if (pack / "manifest.json").is_file():
   142              return pack
   143          if pack == base:
   144              break
   145      return None
   146  
   147  
   148  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   149      from cut import run as cutrun
   150      from product import music
   151      parts, beds = [], {}
   152      for i, (path, pr) in enumerate(media):
   153          try:
   154              if not pr:
   155                  raise ValueError("media cannot be probed; absence of audio is unverified")
   156              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   157              if not streams:
   158                  continue
   159              if len(streams) != 1:
   160                  raise ValueError("additional audio streams have no verified provenance")
   161              pack = owner(ctx, path)
   162              if pack is None:
   163                  raise ValueError("audio has no owning manifest")
   164              man = ctx.json(pack / "manifest.json", {}) or {}
   165              work = tmp / f"shipped-{i}"
   166              work.mkdir()
   167              if pack in packs.values():
   168                  if pack not in replayed:
   169                      raise ValueError("source/final audio replay failed")
   170                  if path.name == "final-9x16.mp4":
   171                      continue  # already checked by the source/EDL replay
   172                  if path.name == "proxy-480.mp4":
   173                      expected = work / "proxy.m4a"
   174                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   175                  elif path.name == "original-excerpts-360.mp4":
   176                      src = replayed[pack]
   177                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   178                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   179                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   180                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   181                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   182                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   183                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   184                  else:
   185                      raise ValueError("no independent audio replay for this cut output")
   186              elif man.get("pipeline") == "product":
   187                  scenes = pack / "scenes.json"
   188                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   189                             for e in man.get("outputs", []) if isinstance(e, dict)):
   190                      raise ValueError("product scenes are missing or changed")
   191                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   192                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   193                  if len(matches) != 1:
   194                      raise ValueError("audio is not identified by one product render")
   195                  fmt = matches[0]
   196                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   197                  if not _num(duration) or duration <= 0:
   198                      raise ValueError("invalid music duration")
   199                  if duration not in beds:
   200                      ctx.sha(music.__file__)
   201                      bed = tmp / f"bed-{len(beds)}.m4a"
   202                      music.build_bed(bed, duration, tmp / "music")
   203                      beds[duration] = bed
   204                  film = pack / fmt["render"]["output"]
   205                  if film.parent != pack:
   206                      raise ValueError("product film path is outside its pack")
   207                  expected = work / "film.mp4"
   208                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   209                  if path != film:
   210                      encoded = work / "proxy.m4a"
   211                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   212                      expected = encoded
   213              else:
   214                  raise ValueError("no independently replayable audio provenance")
   215              same_audio(ctx, expected, path)
   216              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   217          except Exception as exc:
   218              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   219          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   220      return parts
   221  
   222  
   223  def provenance_parts(ctx):
   224      from cut import provenance as prov
   225      vs = daylib.versions(ctx)
   226      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   227      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   228      for p, pr in media:
   229          pack = owner(ctx, p)
   230          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   231              packs[ctx.rel(pack)] = pack
   232      parts, tmp = [], checklib.tempdir("hg6-prov-")
   233      try:
   234          meas, recs, replayed = {}, {}, {}
   235          for v, pack in packs.items():
   236              man = ctx.json(pack / "manifest.json", {}) or {}
   237              try:
   238                  src, doc = _source(ctx, pack, man)
   239                  raw, key = src.parent, str(src)
   240                  if key not in meas:
   241                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   242                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   243                      raise ValueError("measurement differs from verified source footage")
   244                  recs[v] = (meas[key], doc, raw, man)
   245              except Exception as exc:  # a failed measurement never clears provenance
   246                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   247          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   248                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   249                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   250          controls = []
   251          for m, doc, raw, _ in recs.values():
   252              if "error" in m or not doc.get("audio_master"):
   253                  continue
   254              try:
   255                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   256                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   257                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   258                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   259              except Exception as exc:  # noqa: BLE001
   260                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   261          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   262                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   263          for v, pack in packs.items():
   264              r = recs.get(v)
   265              rj = ctx.json(pack / "render.json", {}) or {}
   266              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   267              if not r or "error" in r[0]:
   268                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   269                  continue
   270              m, doc, raw, man = r
   271              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   272                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   273              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   274                      and rec.get("source_file") == m.get("source_file") and corr
   275                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   276              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   277                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   278              try:
   279                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   280                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   281              except Exception as exc:
   282                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   283              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   284              rights = ctx.json(pack / "rights.json", {}) or {}
   285              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   286              says_synth = bool(TTS.search(NEG.sub("", decl)))
   287              if m.get("voice") == "synthetic":
   288                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   289                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   290              else:
   291                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   292                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   293              if man.get("postable") is not False:
   294                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   295              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   296          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   297      finally:
   298          checklib.rmtree(tmp)
   299      return parts
   300  
   301  
   302  def generated(ctx):
   303      base = ctx.path("assets/generated")
   304      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   305  
   306  
   307  def visual_parts(ctx, tmp):
   308      tmp.mkdir(parents=True, exist_ok=True)
   309      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   310      counts = {k: 0 for k in bad}
   311  
   312      def frames(group, src, times, questions):
   313          counts[group] += 1
   314          ctx.sha(src)
   315          for t in times:
   316              ref = f"hg6-frame-{len(jobs)}"
   317              png = tmp / f"{ref}.png"
   318              if _grab(ctx, src, t, png):
   319                  jobs.append((group, ref, png, questions))
   320              else:
   321                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   322  
   323      for g in generated(ctx):
   324          clip = g / "clip.mp4"
   325          pr = checklib.probe(ctx, clip) or {}
   326          dur = float((pr.get("format") or {}).get("duration") or 0)
   327          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   328          if streams != ["video"]:
   329              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   330          if not _num(dur) or dur <= 0:
   331              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   332          else:
   333              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          frames("Day 1", ctx.path(daylib.rel(v, "final-9x16.mp4")), (2, 8, 14, 20), q)
   341      base = ctx.path(O)
   342      for p in sorted(base.rglob("*")):
   343          if p.is_symlink() and p.is_dir():
   344              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   345          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   346              continue
   347          pr = checklib.probe(ctx, p) or {}
   348          vs = checklib.video_stream(pr)
   349          if not vs:
   350              bad["shipped"].append(f"{ctx.rel(p)}: no decodable image/video stream")
   351              continue
   352          duration = float((pr.get("format") or {}).get("duration") or 0)
   353          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   354          if animated and (not _num(duration) or duration <= 0):
   355              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   356              continue
   357          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   358          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   359      with ThreadPoolExecutor(max_workers=6) as ex:
   360          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   361      for (group, ref, _, questions), ans in answers:
   362          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   363              bad[group].append(f"{ref}: flagged or missing Jev answer")
   364      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   365               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   366  
   367  
   368  def job_part(ctx, gens):
   369      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   370      for g in gens:
   371          job = ctx.json(g / "job.json", {}) or {}
   372          jid = job.get("id")
   373          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   374              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   375          else:
   376              by_id[jid] = (g, job)
   377          intent = ctx.json(g / "intent.json", {}) or {}
   378          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   379          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   380                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   381          cap = ctx.json(g / "weekly-cap.json", None)
   382          if cap is not None:
   383              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   384          if not ok:
   385              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   386          if sha:
   387              by_sha.setdefault(sha, set()).add(jid)
   388          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   389          if isinstance(asset, str) and asset:
   390              if asset in by_asset:
   391                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   392              by_asset[asset] = jid
   393      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   394      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   395      for p in manifests:
   396          man = ctx.json(p, {}) or {}
   397          refs = set()
   398          for h in man.get("higgsfield") or []:
   399              n += 1
   400              shipped += p in output_manifests
   401              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   402              if not found:
   403                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   404                  continue
   405              refs.add(h["job_id"])
   406              g, job = found
   407              intent = ctx.json(g / "intent.json", {}) or {}
   408              prompt, credits = h.get("prompt"), h.get("credits")
   409              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   410                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   411              if not ok:
   412                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   413          if p not in output_manifests:
   414              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   415                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   416              continue
   417          used = set()
   418          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   419              if not isinstance(e, dict):
   420                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   421                  continue
   422              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   423              if e.get("asset_id") in by_asset:
   424                  entry_jobs.add(by_asset[e["asset_id"]])
   425              name = e.get("path") or e.get("file")
   426              if isinstance(name, str) and name:
   427                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   428                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   429                  for g in gens:
   430                      if src.resolve() == (g / "clip.mp4").resolve():
   431                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   432              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   433                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   434              used.update(entry_jobs)
   435          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   436          used.update(rights.get("job_ids") or [])
   437          if not used <= refs:
   438              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   439      for path in sorted(ctx.path(O).rglob("*")):
   440          if not path.is_file() or path.suffix.lower() not in VIDEO:
   441              continue
   442          jobs = by_sha.get(ctx.sha(path), set())
   443          if jobs:
   444              pack = owner(ctx, path)
   445              refs = {h.get("job_id") for h in (ctx.json(pack / "manifest.json", {}) or {}).get("higgsfield", []) if isinstance(h, dict)} if pack else set()
   446              if not jobs <= refs:
   447                  bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   448      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   449              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   450  
   451  
   452  def run(ctx):
   453      parts = []
   454      man = ctx.json(f"{B}/manifest.json", {}) or {}
   455      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   456      job = ctx.json(f"{B}/job.json", {}) or {}
   457      intent = ctx.json(f"{B}/intent.json", {}) or {}
   458      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   459      clip_sha = ctx.sha(f"{B}/clip.mp4")
   460      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   461      frames = jf.get("frames", [])
   462      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   463      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   464      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   465                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   466      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   467      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   468      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   469      h = (man.get("higgsfield") or [{}])[0]
   470      prompt = (job.get("params") or {}).get("prompt", "")
   471      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   472                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   473                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   474                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   475      tmp = checklib.tempdir("hg6-")
   476      try:
   477          parts.extend(visual_parts(ctx, tmp))
   478          parts.append(job_part(ctx, generated(ctx)))
   479      finally:
   480          checklib.rmtree(tmp)
   481      voice = []
   482      for v in daylib.versions(ctx):
   483          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   484          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   485          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   486          synth = bool(TTS.search(NEG.sub("", decl)))
   487          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   488              voice.append(f"{v}: synthetic voice not declared or postable")
   489          if m.get("postable") is not False:
   490              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   491              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   492                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   493      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   494      parts.extend(provenance_parts(ctx))
   495      for v in daylib.versions(ctx):
   496          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   497          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   498      return ctx.all_of(parts)

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 50ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

codex
I’m using the Karpathy review guidelines to keep this focused on verified scoring defects. HG6 now replays audio and scans shipped media; I’ll check those paths against the rubric and tracked limitations.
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
findings.py
index.py
runner.py
tests
vrubric.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 223 367' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 231ms:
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

 succeeded in 265ms:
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

 succeeded in 298ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}

 succeeded in 313ms:
   223  def provenance_parts(ctx):
   224      from cut import provenance as prov
   225      vs = daylib.versions(ctx)
   226      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   227      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   228      for p, pr in media:
   229          pack = owner(ctx, p)
   230          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   231              packs[ctx.rel(pack)] = pack
   232      parts, tmp = [], checklib.tempdir("hg6-prov-")
   233      try:
   234          meas, recs, replayed = {}, {}, {}
   235          for v, pack in packs.items():
   236              man = ctx.json(pack / "manifest.json", {}) or {}
   237              try:
   238                  src, doc = _source(ctx, pack, man)
   239                  raw, key = src.parent, str(src)
   240                  if key not in meas:
   241                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   242                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   243                      raise ValueError("measurement differs from verified source footage")
   244                  recs[v] = (meas[key], doc, raw, man)
   245              except Exception as exc:  # a failed measurement never clears provenance
   246                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   247          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   248                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   249                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   250          controls = []
   251          for m, doc, raw, _ in recs.values():
   252              if "error" in m or not doc.get("audio_master"):
   253                  continue
   254              try:
   255                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   256                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   257                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   258                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   259              except Exception as exc:  # noqa: BLE001
   260                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   261          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   262                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   263          for v, pack in packs.items():
   264              r = recs.get(v)
   265              rj = ctx.json(pack / "render.json", {}) or {}
   266              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   267              if not r or "error" in r[0]:
   268                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   269                  continue
   270              m, doc, raw, man = r
   271              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   272                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   273              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   274                      and rec.get("source_file") == m.get("source_file") and corr
   275                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   276              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   277                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   278              try:
   279                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   280                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   281              except Exception as exc:
   282                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   283              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   284              rights = ctx.json(pack / "rights.json", {}) or {}
   285              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   286              says_synth = bool(TTS.search(NEG.sub("", decl)))
   287              if m.get("voice") == "synthetic":
   288                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   289                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   290              else:
   291                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   292                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   293              if man.get("postable") is not False:
   294                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   295              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   296          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   297      finally:
   298          checklib.rmtree(tmp)
   299      return parts
   300  
   301  
   302  def generated(ctx):
   303      base = ctx.path("assets/generated")
   304      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   305  
   306  
   307  def visual_parts(ctx, tmp):
   308      tmp.mkdir(parents=True, exist_ok=True)
   309      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   310      counts = {k: 0 for k in bad}
   311  
   312      def frames(group, src, times, questions):
   313          counts[group] += 1
   314          ctx.sha(src)
   315          for t in times:
   316              ref = f"hg6-frame-{len(jobs)}"
   317              png = tmp / f"{ref}.png"
   318              if _grab(ctx, src, t, png):
   319                  jobs.append((group, ref, png, questions))
   320              else:
   321                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   322  
   323      for g in generated(ctx):
   324          clip = g / "clip.mp4"
   325          pr = checklib.probe(ctx, clip) or {}
   326          dur = float((pr.get("format") or {}).get("duration") or 0)
   327          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   328          if streams != ["video"]:
   329              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   330          if not _num(dur) or dur <= 0:
   331              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   332          else:
   333              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          frames("Day 1", ctx.path(daylib.rel(v, "final-9x16.mp4")), (2, 8, 14, 20), q)
   341      base = ctx.path(O)
   342      for p in sorted(base.rglob("*")):
   343          if p.is_symlink() and p.is_dir():
   344              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   345          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   346              continue
   347          pr = checklib.probe(ctx, p) or {}
   348          vs = checklib.video_stream(pr)
   349          if not vs:
   350              bad["shipped"].append(f"{ctx.rel(p)}: no decodable image/video stream")
   351              continue
   352          duration = float((pr.get("format") or {}).get("duration") or 0)
   353          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   354          if animated and (not _num(duration) or duration <= 0):
   355              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   356              continue
   357          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   358          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   359      with ThreadPoolExecutor(max_workers=6) as ex:
   360          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   361      for (group, ref, _, questions), ans in answers:
   362          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   363              bad[group].append(f"{ref}: flagged or missing Jev answer")
   364      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   365               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   366  
   367  

2026-11-20T11:37:20.809194Z ERROR rmcp::transport::worker: worker quit with fatal: Client error: HTTP request failed: http/request failed: error sending request for url (http://127.0.0.1:11461/mcp), when send initialized notification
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/checks 03-pipelines/cut/tests 03-pipelines/cut 03-pipelines/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

03-pipelines/cut/tests:
__init__.py
__pycache__
test_assemble.py
test_core.py
test_provenance.py
test_recipes.py
test_review_fixes.py
test_zab68_privacy.py

03-pipelines/product:
PIPELINE.md
__init__.py
__pycache__
build.py
capture.py
checks.py
claimcheck.py
claims.py
cli.py
demo-origins.json
fidelity.py
footage.py
jevcheck.py
music.py
plan.py
procs.py
qc.py
render.py
revise.py
tests
tick.py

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 74ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 50ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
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

 succeeded in 16ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|provenance|shipped_audio|delivered_audio|job_part' 03-pipelines/verify/tests/test_verify.py 03-pipelines/cut/render.py 03-pipelines/product/render.py 03-pipelines/cut/run.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
03-pipelines/cut/run.py:35:from . import provenance as prov
03-pipelines/cut/run.py:466:        # what the render mounted and measured, written from the built project and the measured audio (D2, D5, D7, HG6 re-check it)
03-pipelines/cut/run.py:472:            "audio_provenance": prov.audio_provenance(cm.raw_dir(day, root), src_doc, tmp=work / "provenance")})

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1 190' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'load|exec|exception|all_of|nocache|checks' 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'assemble_audio|loudnorm|ffmpeg|shortest|proxy|music' 03-pipelines/cut/render.py 03-pipelines/product/render.py 03-pipelines/product/music.py 03-pipelines/cut/common.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 4ms:
03-pipelines/cut/render.py:48:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:70:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:77:    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
03-pipelines/cut/render.py:78:    pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
03-pipelines/cut/render.py:79:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
03-pipelines/cut/render.py:82:        raise cm.CutError("loudnorm pass 1 gave no measurement")
03-pipelines/cut/render.py:84:    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
03-pipelines/cut/render.py:87:    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
03-pipelines/cut/render.py:88:    # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
03-pipelines/cut/render.py:95:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
03-pipelines/cut/render.py:316:    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
03-pipelines/cut/render.py:317:               "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
03-pipelines/cut/render.py:323:    r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
03-pipelines/cut/render.py:332:    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
03-pipelines/cut/render.py:334:    info = loudnorm(raw, norm)
03-pipelines/cut/render.py:365:    return {"loudnorm": ln, "loudness": m, "target_tp": tp, "blocks": blocks}
03-pipelines/cut/render.py:369:    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
03-pipelines/cut/render.py:371:    return norm, loudnorm(raw, norm, tp=tp)
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/render.py:377:        cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
03-pipelines/cut/render.py:382:    raise cm.CutError(f"proxy is {dst.stat().st_size} bytes, over {max_bytes}")
03-pipelines/cut/render.py:386:    cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
03-pipelines/cut/render.py:392:    cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
03-pipelines/product/render.py:81:    e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
03-pipelines/product/render.py:98:    c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
03-pipelines/product/render.py:102:    args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
03-pipelines/product/render.py:104:        args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
03-pipelines/product/music.py:1:"""An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).
03-pipelines/product/music.py:126:    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
03-pipelines/product/music.py:127:    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
03-pipelines/product/music.py:128:                   f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
03-pipelines/product/music.py:135:    """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
03-pipelines/product/music.py:137:    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
03-pipelines/product/music.py:140:    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
03-pipelines/cut/common.py:4:reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
03-pipelines/cut/common.py:118:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:119:    return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
03-pipelines/cut/common.py:135:    for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
03-pipelines/cut/common.py:173:    ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
03-pipelines/cut/common.py:226:    r = sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af",

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 56ms:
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
   146          mand = [{"name": n + " (full text)", "ok": True, "detail": "d"} for n in runner.ASTRA_MANDATORY]
   147          gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
   148          parts = [gap if p["name"].startswith(runner.ASTRA_GAP_PART) else p for p in mand]
   149          recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=parts))
   150          s = runner.score(rows, recs, self.nofind)
   151          self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
   152          planted = {"name": "planted: a code pass over an Astra fail is flagged", "ok": False, "detail": "x"}
   153          recs["I4"] = rec(False, 0, parts=mand + [planted])                    # I4 lost its 2 points on a planted part alone, gap held
   154          self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # 98 passes
   155          recs["I4"] = rec(False, 0, parts=[p for p in mand if not p["name"].startswith("the scorecard is not stale")])
   156          s = runner.score(rows, recs, self.nofind)
   157          self.assertFalse(s["pass"])                                          # a missing mandatory part (staleness) fails the run
   158          recs["I4"] = rec(False, 0, parts=[dict(p, ok=False) if p["name"].startswith("the 8 Astra sections") else p for p in mand])
   159          self.assertFalse(runner.score(rows, recs, self.nofind)["pass"])      # so does a failed independence part
   160  
   161      def test_scorecard_has_one_row_per_id(self):
   162          doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   163          for r in self.rows:
   164              self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   165                                    "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   166          md = runner.scorecard_md(doc, self.rows, self.ok)
   167          for r in self.rows:
   168              self.assertEqual(md.count(f"| {r.id} |"), 1)
   169  
   170  
   171  class CodeGateTests(Tmp):
   172      """The planted test: a changed check with no Sol review record scores 0."""
   173  
   174      def review(self, rid="Z1", body="print(1)\n", verdict="clean", model="gpt-6.1-sol", sandbox="read-only", model_out=None, confirm=False):
   175          rel = f"08-audit/checks/{rid}.py"
   176          self.put(rel, body)
   177          sha = sha256_file(self.root / rel)
   178          out = model_out if model_out is not None else f"No findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"
   179          tdir = "08-audit/checks/reviews/transcripts"
   180          self.put(f"{tdir}/{rid}.md", self.session(out, model=model, sandbox=sandbox))
   181          self.put(f"{tdir}/{rid}.exit", "0\n")
   182          conf = None
   183          if confirm:
   184              conf = f"{tdir}/{rid}-confirm.md"
   185              self.put(conf, self.session(f"Final bytes reviewed {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"))
   186              self.put(f"{tdir}/{rid}-confirm.exit", "0\n")
   187          codegate.write_record(self.root, rid, rel, transcript_rel=f"{tdir}/{rid}.md", verdict=verdict, confirm_transcript_rel=conf)
   188          return rel
   189  
   190      def test_a_reviewed_check_is_accepted(self):

 succeeded in 114ms:
03-pipelines/verify/runner.py:1:"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
03-pipelines/verify/runner.py:7:  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
03-pipelines/verify/runner.py:36:LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
03-pipelines/verify/runner.py:50:    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
03-pipelines/verify/runner.py:52:            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
03-pipelines/verify/runner.py:59:    if P["checks"].is_dir():
03-pipelines/verify/runner.py:60:        for f in sorted(P["checks"].glob("*.json")):
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:74:    spec.loader.exec_module(mod)
03-pipelines/verify/runner.py:95:    src_rel = f"08-audit/checks/{row.id}.py"
03-pipelines/verify/runner.py:110:            res = load_check(src)(cx)
03-pipelines/verify/runner.py:137:        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
03-pipelines/verify/runner.py:178:    its planted checks and lose its 2 points alone)."""
03-pipelines/verify/runner.py:262:        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
03-pipelines/verify/runner.py:264:        spec.loader.exec_module(mod)
03-pipelines/verify/runner.py:267:        return [f"HG3 patterns not loadable: {type(exc).__name__}"]
03-pipelines/verify/runner.py:306:    rows = vrubric.load(root)
03-pipelines/verify/runner.py:314:            P["checks"].mkdir(parents=True, exist_ok=True)
03-pipelines/verify/runner.py:349:                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{name}/checks/{r.id}.json",
03-pipelines/verify/runner.py:350:                         "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
03-pipelines/verify/codegate.py:3:A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
03-pipelines/verify/codegate.py:16:Two checks keep a builder from writing the evidence it is judged by:
03-pipelines/verify/codegate.py:34:REVIEWS = "08-audit/checks/reviews"
03-pipelines/verify/codegate.py:67:def _load(path: Path) -> dict | None:
03-pipelines/verify/codegate.py:69:        d = json.loads(path.read_text(encoding="utf-8"))
03-pipelines/verify/codegate.py:101:                r = json.loads(ln)
03-pipelines/verify/codegate.py:193:                    r = json.loads(ln)
03-pipelines/verify/codegate.py:196:                pl = r.get("payload") or {}
03-pipelines/verify/codegate.py:215:    body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
03-pipelines/verify/codegate.py:216:    tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
03-pipelines/verify/codegate.py:270:    rec = _load(root / REVIEWS / f"{rid}.json")
03-pipelines/verify/codegate.py:301:    rec = _load(root / REVIEWS / "_core.json")

exec
/bin/zsh -lc 'ls -la 08-audit 08-audit/gate-tests 08-audit/checks/reviews' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit:
total 696
drwxr-xr-x@  11 zero-suminc.  staff     352 Nov 20 03:08 .
drwxr-xr-x@  18 zero-suminc.  staff     576 Nov 20 03:27 ..
drwxr-xr-x@   7 zero-suminc.  staff     224 Nov 20 03:05 acceptance-01
drwxr-xr-x@   3 zero-suminc.  staff      96 Nov 20 03:08 acceptance-02
drwxr-xr-x@  50 zero-suminc.  staff    1600 Nov 19 22:53 checks
-rw-------@   1 zero-suminc.  staff  334650 Nov 19 21:12 findings.jsonl
drwxr-xr-x@  14 zero-suminc.  staff     448 Nov 20 03:25 gate-tests
drwxr-xr-x@ 103 zero-suminc.  staff    3296 Nov 19 22:44 judge-runs
drwxr-xr-x@  55 zero-suminc.  staff    1760 Nov 19 20:48 reviews
-rw-r--r--@   1 zero-suminc.  staff   18720 Nov 19 09:41 status_page.py
drwxr-xr-x@   4 zero-suminc.  staff     128 Nov 19 13:16 verify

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
drwxr-xr-x@ 546 zero-suminc.  staff  17472 Nov 20 03:36 transcripts

08-audit/gate-tests:
total 40
drwxr-xr-x@ 14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 14:00 b1
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 20 02:12 b3
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@  1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@  1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 87 zero-suminc.  staff  2784 Nov 20 03:36 fixes
-rw-r--r--@  1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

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
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_b1_acceptance.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_retained_evidence.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_spoken_and_cuts.py
test_c2_suite_isolation.py
test_c3_acceptance.py
test_c4_sol_findings.py
test_d1_sol_findings.py
test_d2_sol_findings.py
test_d3_acceptance.py
test_d4_acceptance.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d7_acceptance.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e2_evidence.py
test_e2_sol_findings.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_embedded_text.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_sol_findings.py
test_h2_acceptance.py
test_h2_rendered_evidence.py
test_h2_review_regressions.py
test_h2_sol_findings.py
test_hg1_destination_findings.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg4_acceptance.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg5_acceptance.py
test_hg6_acceptance.py
test_hg7_acceptance.py
test_hg7_sol_findings.py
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
test_zab68_sol_release.py

hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py 1 190' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 311 383' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 54 89' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 16ms:
   311          raise cm.CutError("hyperframes render failed: " + ((r.stdout or "") + (r.stderr or "")).strip()[-600:])
   312      return out
   313  
   314  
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
   376      for vb in (650, 480, 340):
   377          cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   378                     "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   379                     "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=600)
   380          if dst.stat().st_size <= max_bytes:
   381              return dst
   382      raise cm.CutError(f"proxy is {dst.stat().st_size} bytes, over {max_bytes}")
   383  

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 135ms:
     1  """An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).
     2  
     3  The bed is a slow A-minor pad (detuned sines, long attack) with a soft plucked figure on top. It is the same on every
     4  run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
     5  and encoded once to AAC (.m4a), so the muxer only copies it.
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import math
    11  import struct
    12  import wave
    13  from pathlib import Path
    14  
    15  from . import procs
    16  
    17  SR = 48000
    18  TARGET_LUFS = -14.0
    19  TARGET_TP = -1.5
    20  # A natural minor: Am9, Fmaj7, Cadd9, Gsus2 -> one chord per bar, 72 bpm, 4 beats a bar.
    21  BPM = 72.0
    22  CHORDS = [  # (root_hz, [intervals in semitones from root])
    23      (110.00, [0, 7, 12, 15, 19]),   # A  : A E A C E
    24      (87.31,  [0, 7, 12, 16, 19]),   # F  : F C F A C
    25      (130.81, [0, 7, 12, 16, 19]),   # C  : C G C E G
    26      (98.00,  [0, 7, 12, 14, 19]),   # G  : G D G A D
    27  ]
    28  PLUCK_PATTERN = [12, 19, 24, 19, 15, 19, 12, 7]   # semitones above the root, one per eighth note
    29  
    30  
    31  def hz(root: float, semis: float) -> float:
    32      return root * 2 ** (semis / 12.0)
    33  
    34  
    35  def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
    36      """Return (left, right) float lists of duration_s * SR samples. Deterministic."""
    37      n = int(round(duration_s * SR))
    38      left = [0.0] * n
    39      right = [0.0] * n
    40      beat = 60.0 / BPM
    41      bar = 4 * beat
    42      # pad: each bar a chord, 2.4 s attack and release overlap, two detuned voices per note and channel
    43      nbars = int(math.ceil(duration_s / bar)) + 1
    44      for b in range(nbars):
    45          root, ints = CHORDS[b % len(CHORDS)]
    46          t0 = b * bar
    47          length = bar + 2.4
    48          for k, st in enumerate(ints):
    49              f = hz(root, st)
    50              amp = 0.055 if k else 0.08
    51              for ch, detune in ((left, 0.997), (right, 1.003)):
    52                  _add_voice(ch, t0, length, f * detune, amp, attack=2.4, release=2.4, n=n)
    53      # pluck figure from bar 2, eighth notes
    54      step = beat / 2
    55      steps = int(duration_s / step)
    56      for i in range(steps):
    57          t = i * step
    58          if t < 2 * bar:
    59              continue
    60          root, _ = CHORDS[int(t // bar) % len(CHORDS)]
    61          semis = PLUCK_PATTERN[i % len(PLUCK_PATTERN)]
    62          accent = 1.0 if i % 8 == 0 else 0.62
    63          f = hz(root * 2, semis)
    64          pan = 0.35 + 0.3 * math.sin(i * 0.7)
    65          for ch, g in ((left, 1.0 - pan), (right, pan)):
    66              _add_pluck(ch, t, f, 0.05 * accent * g * 1.6, n=n)
    67      # master fade in and out
    68      fin, fout = int(1.5 * SR), int(2.5 * SR)
    69      for ch in (left, right):
    70          for i in range(min(fin, n)):
    71              ch[i] *= i / fin
    72          for i in range(min(fout, n)):
    73              ch[n - 1 - i] *= i / fout
    74      return [(left, right)]
    75  
    76  
    77  def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
    78      i0 = int(t0 * SR)
    79      cnt = int(length * SR)
    80      w = 2 * math.pi * f / SR
    81      a, r = int(attack * SR), int(release * SR)
    82      for j in range(cnt):
    83          i = i0 + j
    84          if i >= n:
    85              break
    86          if i < 0:
    87              continue
    88          env = 1.0
    89          if j < a:
    90              env = 0.5 - 0.5 * math.cos(math.pi * j / a)
    91          elif j > cnt - r:
    92              env = 0.5 - 0.5 * math.cos(math.pi * (cnt - j) / r)
    93          ch[i] += amp * env * (math.sin(w * j) + 0.25 * math.sin(2 * w * j))
    94  
    95  
    96  def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
    97      i0 = int(t0 * SR)
    98      cnt = int(1.4 * SR)
    99      w = 2 * math.pi * f / SR
   100      for j in range(cnt):
   101          i = i0 + j
   102          if i >= n:
   103              break
   104          env = math.exp(-j / (0.28 * SR)) * min(1.0, j / (0.004 * SR))
   105          ch[i] += amp * env * (math.sin(w * j) + 0.3 * math.sin(2 * w * j + 0.5))
   106  
   107  
   108  def write_wav(path: Path, duration_s: float) -> Path:
   109      (left, right), = synth(duration_s)
   110      peak = max(max(abs(x) for x in left), max(abs(x) for x in right)) or 1.0
   111      scale = 0.89 / peak
   112      frames = bytearray()
   113      pack = struct.Struct("<hh").pack
   114      for l, r in zip(left, right):
   115          frames += pack(int(max(-1.0, min(1.0, l * scale)) * 32767), int(max(-1.0, min(1.0, r * scale)) * 32767))
   116      path.parent.mkdir(parents=True, exist_ok=True)
   117      with wave.open(str(path), "wb") as w:
   118          w.setnchannels(2)
   119          w.setsampwidth(2)
   120          w.setframerate(SR)
   121          w.writeframes(bytes(frames))
   122      return path
   123  
   124  
   125  def measure(path: Path) -> dict:
   126      """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
   127      p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
   128                     f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
   129      txt = p.stderr
   130      i = txt.rfind("{")
   131      return json.loads(txt[i:txt.rfind("}") + 1])
   132  
   133  
   134  def normalise_encode(wav: Path, dest: Path) -> dict:
   135      """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
   136      m = measure(wav)
   137      flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
   138             f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
   139      dest.parent.mkdir(parents=True, exist_ok=True)
   140      p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
   141                     "-ar", "48000", "-ac", "2", str(dest)], timeout=300)
   142      if p.returncode:
   143          raise RuntimeError("audio encode failed: " + p.stderr[-300:])
   144      return {"pass1": m}
   145  
   146  
   147  def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
   148      """Synthesize, normalise and encode one bed. Returns a record for the manifest."""
   149      work.mkdir(parents=True, exist_ok=True)
   150      wav = work / (dest.stem + ".wav")
   151      write_wav(wav, duration_s)
   152      info = normalise_encode(wav, dest)
   153      wav.unlink(missing_ok=True)
   154      return {"file": dest.name, "duration_s": duration_s, "synth": "stdlib additive, A natural minor, 72 bpm", **info}

 succeeded in 140ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'excerpt|audio|proxy' 03-pipelines/cut/pack.py 03-pipelines/cut/run.py 03-pipelines/product/build.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 78ms:
03-pipelines/cut/pack.py:128:          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
03-pipelines/cut/run.py:44:              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
03-pipelines/cut/run.py:45:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json",
03-pipelines/cut/run.py:51:EXCERPTS = "original-excerpts-360.mp4"
03-pipelines/cut/run.py:252:def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
03-pipelines/cut/run.py:253:    """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
03-pipelines/cut/run.py:254:    audio = ["-c:a", "aac", "-b:a", "28k", "-ac", "1"] if keep_audio else ["-an"]
03-pipelines/cut/run.py:256:               "-maxrate", f"{int(ORIGINAL_PROXY_KBPS * 1.5)}k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30", *audio,
03-pipelines/cut/run.py:261:def excerpt_intervals(edl: dict, src_dur: float, secs: float = EXCERPT_SECONDS) -> tuple[list[dict], list[dict]]:
03-pipelines/cut/run.py:263:    Returns (intervals [{src_s, src_e, x_s}] in excerpt time, per-cut windows)."""
03-pipelines/cut/run.py:283:def excerpt_time(intervals: list[dict], t: float) -> float:
03-pipelines/cut/run.py:287:    raise cm.CutError(f"source time {t:.2f} s is not in the excerpts")
03-pipelines/cut/run.py:290:def make_excerpts(video: Path, edl: dict, src_dur: float, work: Path, dst_video: Path, *, handle=None, use_jev: bool | None = None) -> dict:
03-pipelines/cut/run.py:292:    the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
03-pipelines/cut/run.py:293:    ivs, wins = excerpt_intervals(edl, src_dur)
03-pipelines/cut/run.py:299:    full = work / "excerpts-full.mp4"
03-pipelines/cut/run.py:302:    masked, first, masks, last = sens.mask_loop(full, work / "excerpt-scan", work / "excerpts-masked.mp4", handle=handle, keep_audio=True, use_jev=use_jev)
03-pipelines/cut/run.py:303:    make_original_proxy(masked, dst_video)
03-pipelines/cut/run.py:304:    return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
03-pipelines/cut/run.py:306:                                                                                    "x_s": excerpt_time(ivs, w["before"][0])},
03-pipelines/cut/run.py:308:                                                                          "x_s": excerpt_time(ivs, w["after"][0])}} for w in wins],
03-pipelines/cut/run.py:389:            # new footage: the old take picks and restore points describe other audio, so choose again and drop them
03-pipelines/cut/run.py:462:        r = rnd.render_final(edl, plan, Path(i["video"]), Path(i["audio48"]), work, final, masker=masker)
03-pipelines/cut/run.py:466:        # what the render mounted and measured, written from the built project and the measured audio (D2, D5, D7, HG6 re-check it)
03-pipelines/cut/run.py:472:            "audio_provenance": prov.audio_provenance(cm.raw_dir(day, root), src_doc, tmp=work / "provenance")})
03-pipelines/cut/run.py:480:        say("original excerpts for the review page (scanned and masked)")
03-pipelines/cut/run.py:481:        ex = make_excerpts(Path(i["video"]), edl, i["duration_s"], work / "excerpts", pack_dir / EXCERPTS, handle=h)
03-pipelines/cut/run.py:483:        atomic.atomic_write_json(pack_dir / "excerpts.json", ex)
03-pipelines/cut/run.py:484:        red["excerpts"] = {"video": EXCERPTS, "video_sha256": ex["video_sha256"], **ex["scan"]}
03-pipelines/cut/run.py:488:        say("proxy, cover, proof shot, captions")
03-pipelines/cut/run.py:489:        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
03-pipelines/cut/run.py:510:        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=ex)
03-pipelines/product/build.py:1:"""Build the product film set: validate and gate the plan, make the audio beds, render three formats, write the records.
03-pipelines/product/build.py:24:PROXY_NAMES = {"16x9": "proxy-16x9.mp4", "9x16": "proxy-9x16.mp4", "1x1": "proxy-1x1.mp4"}
03-pipelines/product/build.py:25:AUDIO_REL = "assets/audio"
03-pipelines/product/build.py:64:    side = render.work_dir() / "audio" / f"bed-{int(round(total_s))}s.recipe"
03-pipelines/product/build.py:68:    music.build_bed(dest, float(total_s), render.work_dir() / "audio")
03-pipelines/product/build.py:74:def make_proxy(src: Path, dest: Path) -> dict:
03-pipelines/product/build.py:79:                   "-metadata", "comment=proxy of " + src.name + "; simplified recreation", str(tmp)], timeout=900)
03-pipelines/product/build.py:81:        raise render.RenderError("proxy failed: " + p.stderr[-300:])
03-pipelines/product/build.py:88:    """Render every format of `doc` into `dest`. Returns {aspect: render_format result + beds + proxy}."""
03-pipelines/product/build.py:95:        audio = bed(total, force=force and force_ids is None)
03-pipelines/product/build.py:96:        r = render.render_format(aspect, fmt, dest / OUT_NAMES[aspect], audio, brand=brand, force=force, force_ids=force_ids)
03-pipelines/product/build.py:97:        r["audio"] = {"file": audio.name, "sha256": sha256_file(audio)}
03-pipelines/product/build.py:98:        r["proxy"] = make_proxy(dest / OUT_NAMES[aspect], dest / PROXY_NAMES[aspect])
03-pipelines/product/build.py:110:        fmt["render"] = {k: r[k] for k in ("output", "output_sha256", "duration_s", "audio", "proxy")}
03-pipelines/product/build.py:138:         "`.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files "
03-pipelines/product/build.py:173:              "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"]
03-pipelines/product/build.py:210:        mb.add_output(dest / r["proxy"]["file"], f"proxy-{aspect}")

codex
The fresh scans cover files beyond the original b-roll and Day 1 final. I’m now checking the remaining ways a file could escape inspection and whether the audio replay accepts valid pipeline output.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 37ms:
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
   118      def test_audio_outside_day1_requires_provenance(self):
   119          self.fixture()
   120          product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
   121          product.parent.mkdir(parents=True)
   122          shutil.copyfile(self.final, product)
   123          self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
   124                     "outputs": [{"path": product.name, "sha256": self.ctx.sha(product)}]})
   125          self.write(product.parent / "rights.json", {"source": "original synthesised music bed"})
   126          parts = hg6.provenance_parts(self.ctx)
   127          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   128  
   129      def test_audio_only_shipped_file_requires_provenance(self):
   130          self.fixture()
   131          audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
   132          audio.parent.mkdir(parents=True)
   133          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   134          parts = hg6.provenance_parts(self.ctx)
   135          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   136  
   137      def test_added_audio_stream_cannot_hide_behind_the_first(self):
   138          self.fixture()
   139          extra = self.root / "two-streams.mp4"
   140          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   141                  "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy", "-c:a:0", "copy", "-c:a:1", "aac", extra)
   142          shutil.copyfile(extra, self.final)
   143          self.report["final_sha256"] = self.ctx.sha(self.final)
   144          self.write(self.pack / "render.json", self.report)
   145          parts = hg6.provenance_parts(self.ctx)
   146          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   147  
   148      def voice_part(self):
   149          with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
   150              result = hg6.run(self.ctx)
   151          return next(p for p in result["parts"] if "a postable pack with audio" in p["name"])
   152  
   153      def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
   154          from cut.pack import rights_for
   155          self.fixture()
   156          self.doc.update(postable=True, consent_source="ZAB-17")
   157          self.write(self.source.parent / "source.json", self.doc)
   158          self.write(self.pack / "rights.json", rights_for(1, self.doc, "script.json", self.final.name))
   159          self.assertTrue(self.voice_part()["ok"])
   160  
   161      def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
   162          from cut.pack import rights_for
   163          self.fixture()
   164          claimed = dict(self.doc, postable=True, consent_source="ZAB-17")
   165          self.write(self.pack / "rights.json", rights_for(1, claimed, "script.json", self.final.name))
   166          self.assertFalse(self.voice_part()["ok"])
   167  
   168      def test_cut_proxy_audio_replays_from_verified_final(self):
   169          self.fixture()
   170          render.make_proxy(self.final, self.pack / "proxy-480.mp4")
   171          parts = hg6.provenance_parts(self.ctx)
   172          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   173  
   174      def test_cut_outside_day1_receives_the_same_source_replay(self):
   175          self.fixture()
   176          other = self.ctx.path(f"{hg6.O}/day02/v1")
   177          shutil.copytree(self.pack, other)
   178          man = self.ctx.json(other / "manifest.json")
   179          man["pipeline"] = "cut"
   180          self.write(other / "manifest.json", man)
   181          parts = hg6.provenance_parts(self.ctx)
   182          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   183          self.assertTrue(any("day02" in name and "delivered audio" in name for name, _, _ in parts))
   184  
   185      def test_original_excerpt_audio_replays_from_verified_source(self):
   186          from cut import run as cutrun
   187          self.fixture()
   188          edl = self.ctx.json(self.pack / "edl.json")
   189          edl["cuts"] = [{"src_before": 2., "src_after": 3.}]
   190          self.write(self.pack / "edl.json", edl)
   191          man = self.ctx.json(self.pack / "manifest.json")
   192          man["outputs"][0]["sha256"] = self.ctx.sha(self.pack / "edl.json")
   193          self.write(self.pack / "manifest.json", man)
   194          ingested = self.root / "ingested.mp4"
   195          self.ff("-i", self.source, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
   196          intervals, _ = cutrun.excerpt_intervals(edl, 6.)
   197          video = [f"[0:v]trim=start={v['src_s']:.4f}:end={v['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, v in enumerate(intervals)]
   198          audio = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   199          concat = "".join(f"[v{k}][a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=1:a=1[v][a]"
   200          full = self.root / "excerpts.mp4"
   201          self.ff("-i", ingested, "-filter_complex", ";".join(video + audio + [concat]), "-map", "[v]", "-map", "[a]",
   202                  "-c:v", "libx264", "-r", "30", "-c:a", "aac", "-b:a", "96k", full)
   203          cutrun.make_original_proxy(full, self.pack / "original-excerpts-360.mp4")
   204          parts = hg6.provenance_parts(self.ctx)
   205          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   206  
   207      def test_phone_consent_must_match_the_verified_source_record(self):
   208          from cut.pack import rights_for
   209          self.fixture()
   210          self.doc.update(postable=True, consent_source="ZAB-17")
   211          self.write(self.source.parent / "source.json", self.doc)
   212          rights = rights_for(1, dict(self.doc, consent_source="ZAB-18"), "script.json", self.final.name)
   213          self.write(self.pack / "rights.json", rights)
   214          self.assertFalse(self.voice_part()["ok"])
   215  
   216  
   217  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   218  class ProductAudio(Fixture):
   219      ff = Audio.ff
   220  
   221      def fixture(self):
   222          from product import music
   223          self.pack = self.ctx.path(f"{hg6.O}/product")
   224          self.pack.mkdir(parents=True)
   225          bed = self.root / "music.m4a"
   226          music.build_bed(bed, 2., self.root / "music-work")
   227          self.film = self.pack / "film-16x9.mp4"
   228          self.proxy = self.pack / "proxy-16x9.mp4"
   229          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=2", "-i", bed,
   230                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", "-shortest", self.film)
   231          self.ff("-i", self.film, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ac", "2", self.proxy)
   232          self.record()
   233  
   234      def record(self):
   235          scenes = self.pack / "scenes.json"
   236          self.write(scenes, {"formats": {"16x9": {"scenes": [{"dur": 2.}], "render": {
   237              "output": self.film.name, "output_sha256": self.ctx.sha(self.film),
   238              "proxy": {"file": self.proxy.name, "sha256": self.ctx.sha(self.proxy)}}}}})
   239          self.write(self.pack / "manifest.json", {"pipeline": "product", "outputs": [
   240              {"path": p.name, "sha256": self.ctx.sha(p)} for p in (scenes, self.film, self.proxy)]})
   241  
   242      def parts(self):
   243          work = self.root / "replay"
   244          work.mkdir()
   245          media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
   246          return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)
   247  
   248      def test_original_instrumental_music_and_proxy_pass(self):
   249          self.fixture()
   250          parts = self.parts()
   251          self.assertEqual(len(parts), 2)
   252          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   253  
   254      def test_replaced_film_audio_fails_even_with_updated_records(self):
   255          self.fixture()
   256          replacement = self.root / "replacement.mp4"
   257          self.ff("-i", self.film, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   258                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   259          shutil.copyfile(replacement, self.film)
   260          self.record()
   261          parts = self.parts()
   262          self.assertFalse(parts[0][1], parts)
   263  
   264      def test_replaced_proxy_audio_fails_even_with_updated_records(self):
   265          self.fixture()
   266          replacement = self.root / "replacement.mp4"
   267          self.ff("-i", self.proxy, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   268                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   269          shutil.copyfile(replacement, self.proxy)
   270          self.record()
   271          parts = self.parts()
   272          self.assertFalse(parts[1][1], parts)
   273  
   274  
   275  class VisualAndJobs(Fixture):
   276      def fake_grab(self, ctx, src, t, png):
   277          png.write_bytes(Path(src).read_bytes())
   278          return True
   279  
   280      def visual(self, marker, suffix, day=False, unavailable=False):
   281          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   282          path.parent.mkdir(parents=True, exist_ok=True)
   283          path.write_bytes(marker)
   284          def jev(images, questions):
   285              if unavailable:
   286                  return None
   287              data = next(iter(images.values())).read_bytes()
   288              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   289                      for q in questions}
   290          def probe(ctx, src):
   291              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   292          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   293               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   294              return hg6.visual_parts(self.ctx, self.root / "frames")
   295  
   296      def test_generated_face_in_product_film_is_rejected(self):
   297          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   298  
   299      def test_generated_face_in_still_is_rejected(self):
   300          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   301  
   302      def test_day1_generated_screen_without_person_is_rejected(self):
   303          parts = self.visual(b"fake-ui", ".mp4", day=True)
   304          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   305  
   306      def test_recorded_interface_is_allowed(self):
   307          parts = self.visual(b"real-ui", ".mp4")
   308          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   309  
   310      def test_jev_failure_cannot_clear_a_shipped_image(self):
   311          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   312  
   313      def job(self, credits=4.5, prompt="abstract light"):
   314          folder = self.ctx.path("assets/generated/extra")
   315          folder.mkdir(parents=True, exist_ok=True)
   316          (folder / "clip.mp4").write_bytes(b"clip")
   317          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   318          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   319                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   320                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   321          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   322              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   323          return hg6.job_part(self.ctx, [folder])[1]
   324  
   325      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   326          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   327              with self.subTest(value=value):
   328                  self.assertFalse(self.job(credits=value))
   329  
   330      def test_extra_job_prompt_must_match_job_record(self):
   331          self.assertFalse(self.job(prompt="unrelated prompt"))
   332  
   333      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   334          self.assertTrue(self.job())
   335  
   336      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   337          self.assertTrue(self.job())
   338          folder = self.ctx.path("assets/generated/extra")
   339          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   340          output.rename(folder / "manifest.json")
   341          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   342  
   343      def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
   344          self.assertTrue(self.job())
   345          folder = self.ctx.path("assets/generated/orphan")
   346          folder.mkdir()
   347          (folder / "clip.mp4").write_bytes(b"orphan")
   348          self.write(folder / "job.json", {"id": "orphan-job"})
   349          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   350  
   351      def test_shipped_generated_input_needs_its_own_job_reference(self):
   352          self.assertTrue(self.job())
   353          original = self.ctx.path("assets/generated/extra")
   354          folder = self.ctx.path("assets/generated/second")
   355          folder.mkdir()
   356          (folder / "clip.mp4").write_bytes(b"second")
   357          self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
   358          intent = self.ctx.json(original / "intent.json")
   359          intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
   360          self.write(folder / "intent.json", intent)
   361          self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
   362          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   363          doc = self.ctx.json(manifest)
   364          doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
   365          self.write(manifest, doc)
   366          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   367  
   368      def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
   369          self.assertTrue(self.job())
   370          clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
   371          clip.parent.mkdir(parents=True)
   372          shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
   373          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   374  
   375      def test_generated_asset_input_hash_must_match_its_job(self):
   376          self.assertTrue(self.job())
   377          folder = self.ctx.path("assets/generated/extra")
   378          self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
   379              {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
   380          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   381          doc = self.ctx.json(manifest)
   382          doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
   383          self.write(manifest, doc)
   384          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   385  
   386  
   387  if __name__ == "__main__":
   388      unittest.main()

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 148 185' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'nested|basename|video stream|video tracks|extension|HG6.py|audio replay' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/ingest.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 56ms:
08-audit/findings.jsonl:30:{"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:409:{"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","packag
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:580:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles m
08-audit/findings.jsonl:615:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severi

 succeeded in 203ms:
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
    84  def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
    85                   consent_verified: bool = False) -> dict:
    86      """`engine cut swap-footage`: put phone footage in as the day's source. The old rehearsal files stay beside it.
    87      `consent` is a reference only: free text on the command line never makes footage postable. Only a caller that checked
    88      each person's recorded consent (assemble, against rights.json) passes consent_verified=True."""
    89      raw = cm.raw_dir(day, root)
    90      if not clip.exists():
    91          raise cm.CutError(f"{clip} does not exist")
    92      info = cm.probe(clip)
    93      if not any(s["codec_type"] == "video" for s in info["streams"]):
    94          raise cm.CutError(f"{clip} has no video stream")
    95      why = hdr_reason(info)
    96      if why:
    97          raise cm.CutError(HDR_HELP.format(why=why))
    98      cm.require_private_lane("swap-footage")
    99      raw.mkdir(parents=True, exist_ok=True)
   100      dst = raw / f"phone-{clip.stem}{clip.suffix}"
   101      if dst.resolve() != clip.resolve():
   102          shutil.copyfile(clip, dst)
   103      if (raw / "source.json").exists() and json.loads((raw / "source.json").read_text()).get("kind") == "internal_rehearsal":
   104          shutil.copyfile(raw / "source.json", raw / "source.rehearsal.json")
   105      doc = {"schema": "raw-source-v1", "day": int(day), "kind": "phone_footage", "file": dst.name, "sha256": sha256_file(dst),
   106             "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
   107             "capture_clock": None, "postable": bool(consent and consent_verified),
   108             "consent_source": (consent if consent and consent_verified else "consent not recorded"),
   109             "needs_a_person": [] if consent and consent_verified else
   110             ["Record each speaker's written consent in 07-outputs/phone-edits/rights.json and build the day with "
   111              "`engine cut assemble`; a --consent reference alone is not checked and never makes footage postable."]}
   112      atomic.atomic_write_json(raw / "source.json", doc)
   113      if script:
   114          shutil.copyfile(script, raw / "script.json")
   115      return doc

 succeeded in 340ms:
   148  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   149      from cut import run as cutrun
   150      from product import music
   151      parts, beds = [], {}
   152      for i, (path, pr) in enumerate(media):
   153          try:
   154              if not pr:
   155                  raise ValueError("media cannot be probed; absence of audio is unverified")
   156              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   157              if not streams:
   158                  continue
   159              if len(streams) != 1:
   160                  raise ValueError("additional audio streams have no verified provenance")
   161              pack = owner(ctx, path)
   162              if pack is None:
   163                  raise ValueError("audio has no owning manifest")
   164              man = ctx.json(pack / "manifest.json", {}) or {}
   165              work = tmp / f"shipped-{i}"
   166              work.mkdir()
   167              if pack in packs.values():
   168                  if pack not in replayed:
   169                      raise ValueError("source/final audio replay failed")
   170                  if path.name == "final-9x16.mp4":
   171                      continue  # already checked by the source/EDL replay
   172                  if path.name == "proxy-480.mp4":
   173                      expected = work / "proxy.m4a"
   174                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   175                  elif path.name == "original-excerpts-360.mp4":
   176                      src = replayed[pack]
   177                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   178                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   179                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   180                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   181                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   182                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   183                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   184                  else:
   185                      raise ValueError("no independent audio replay for this cut output")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 65 78' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c '
import pathlib, re, subprocess, sys, types
from unittest.mock import patch
sys.dont_write_bytecode = True
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([\"python3\", reader, \"08-audit/checks/HG6.py\"], capture_output=True, text=True, check=True).stdout
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in masked.splitlines())
verify = types.ModuleType(\"verify\"); verify.checklib = types.SimpleNamespace(); verify.daylib = types.SimpleNamespace()
sys.modules[\"verify\"] = verify
cut = types.ModuleType(\"cut\"); cut.run = types.SimpleNamespace(); sys.modules[\"cut\"] = cut
product = types.ModuleType(\"product\"); product.music = types.SimpleNamespace(); sys.modules[\"product\"] = product
ns = {}; exec(compile(source, \"<masked-HG6>\", \"exec\"), ns)
root = pathlib.Path(\"/tmp/hg6-review-in-memory\")
pack = root / ns[\"O\"] / \"day01/v1\"
nested = pack / \"extra/final-9x16.mp4\"
class Temp:
    def __truediv__(self, p): return self
    def mkdir(self, *a, **k): pass
class Ctx:
    def path(self, p): return root / p
    def json(self, *a): return {\"pipeline\": \"cut\"}
    def rel(self, p): return str(p.relative_to(root))
ctx = Ctx()
calls = []
def compare(*args):
    calls.append(True)
    raise ValueError(\"different audio\")
ns[\"same_audio\"] = compare
with patch.object(pathlib.Path, \"is_file\", lambda p: p == pack / \"manifest.json\"):
    actual_owner = ns[\"owner\"](ctx, nested)
    parts = ns[\"shipped_audio_parts\"](ctx, [(nested, {\"streams\": [{\"codec_type\": \"audio\"}]})], {\"v1\": pack}, {pack: root / \"source.mp4\"}, Temp())
print(\"nested_file_is_distinct_from_replayed_final:\", nested "'!= pack / "final-9x16.mp4")
print("nested_owner_is_replayed_pack:", actual_owner == pack)
print("audio_checks_returned:", len(parts))
print("audio_comparisons_performed:", len(calls))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 172ms:
nested_file_is_distinct_from_replayed_final: True
nested_owner_is_replayed_pack: True
audio_checks_returned: 0
audio_comparisons_performed: 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c '
import subprocess
def run(args, data=None):
    return subprocess.run([\"ffmpeg\", \"-nostdin\", \"-v\", \"error\", *args], input=data, capture_output=True, timeout=60)
def frame_at(t):
    p = run([\"-f\", \"lavfi\", \"-i\", \"color=c=red:s=16x16:r=30:d=20\", \"-ss\", str(t), \"-frames:v\", \"1\", \"-f\", \"image2pipe\", \"-c:v\", \"ppm\", \"pipe:1\"])
    return p.returncode, len(p.stdout)
print(\"20_second_clip_frame_at_19_seconds:\", frame_at(19))
print(\"20_second_clip_frame_at_20_seconds:\", frame_at(20))
movie = run([\"-f\", \"lavfi\", \"-i\", \"color=c=red:s=64x64:r=1:d=2\", \"-f\", \"lavfi\", \"-i\", \"color=c=blue:s=32x32:r=1:d=2\", \"-map\", \"0:v\", \"-map\", \"1:v\", \"-c:v\", \"ffv1\", \"-f\", \"matroska\", \"pipe:1\"])
default = run([\"-i\", \"pipe:0\", \"-frames:v\", \"1\", \"-vf\", \"scale=1:1\", \"-pix_fmt\", \"rgb24\", \"-f\", \"rawvideo\", \"pipe:1\"], movie.stdout)
alternate = run([\"-i\", \"pipe:0\", \"-map\", \"0:v:1\", \"-frames:v\", \"1\", \"-vf\", \"scale=1:1\", \"-pix_fmt\", \"rgb24\", \"-f\", \"rawvideo\", \"pipe:1\"], movie.stdout)
print(\"two_video_stream_fixture_encoded:\", movie.returncode == 0)
print(\"default_frame_is_first_stream:\", default.returncode == 0 and len(default.stdout) == 3 and default.stdout[0] > default.stdout[2])
print(\"second_stream_decodes_independently:\", alternate.returncode == 0 and len(alternate.stdout) == 3 and alternate.stdout[2] > alternate.stdout[0])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 656ms:
20_second_clip_frame_at_19_seconds: (0, 781)
20_second_clip_frame_at_20_seconds: (0, 0)
two_video_stream_fixture_encoded: True
default_frame_is_first_stream: True
second_stream_decodes_independently: True

codex
I verified two scoring defects: a nested file named `final-9x16.mp4` skips audio replay, and a valid 20-second Day 1 clip fails the seek at 20 seconds. I also confirmed that ffmpeg’s automatic selection leaves a second video track uninspected.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c '
import pathlib, re, subprocess, sys, types
from unittest.mock import patch
sys.dont_write_bytecode = True
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([\"python3\", reader, \"08-audit/checks/HG6.py\"], capture_output=True, text=True, check=True).stdout
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in masked.splitlines())
checklib = types.SimpleNamespace()
verify = types.ModuleType(\"verify\"); verify.checklib = checklib; verify.daylib = types.SimpleNamespace(versions=lambda ctx: [])
sys.modules[\"verify\"] = verify
ns = {}; exec(compile(source, \"<masked-HG6>\", \"exec\"), ns)
root = pathlib.Path(\"/tmp/hg6-review-in-memory\")
base = root / ns[\"O\"]
film = base / \"product/film-16x9.mp4\"
class Temp:
    def __truediv__(self, p): return self
    def mkdir(self, *a, **k): pass
class Ctx:
    def path(self, p): return root / p
    def sha(self, p): return \"opaque-digest\"
    def rel(self, p): return str(p.relative_to(root))
ctx = Ctx()
checklib.probe = lambda ctx, p: {\"format\": {\"duration\": \"24\"}, \"streams\": [{\"codec_type\": \"video\", \"index\": 0}, {\"codec_type\": \"video\", \"index\": 1}]}
checklib.video_stream = lambda pr: next(s for s in pr[\"streams\"] if s[\"codec_type\"] == \"video\")
checklib.jev_noul = lambda images, questions: {q: .01 for q in questions}
ns[\"generated\"] = lambda ctx: []
grabs = []
def fake_grab(ctx, src, t, png):
    grabs.append(t)
    return True
ns[\"_grab\"] = fake_grab
with patch.object(pathlib.Path, \"rglob\", lambda p, glob: iter([film]) if p == base else iter([])), patch.object(pathlib.Path, \"is_file\", lambda p: p == film), patch.object(pathlib.Path, \"is_symlink\", lambda p: False):
    parts = ns[\"visual_parts\"](ctx, Temp())
print(\"two_video_stream_shipped_part_passes:\", next(ok for name, ok, detail in parts if \"shipped\" in name))
print(\"frame_grabs_for_two_stream_file:\", len(grabs))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 258ms:
two_video_stream_shipped_part_passes: True
frame_grabs_for_two_stream_file: 5

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 334 365' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 127ms:
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          frames("Day 1", ctx.path(daylib.rel(v, "final-9x16.mp4")), (2, 8, 14, 20), q)
   341      base = ctx.path(O)
   342      for p in sorted(base.rglob("*")):
   343          if p.is_symlink() and p.is_dir():
   344              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   345          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   346              continue
   347          pr = checklib.probe(ctx, p) or {}
   348          vs = checklib.video_stream(pr)
   349          if not vs:
   350              bad["shipped"].append(f"{ctx.rel(p)}: no decodable image/video stream")
   351              continue
   352          duration = float((pr.get("format") or {}).get("duration") or 0)
   353          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   354          if animated and (not _num(duration) or duration <= 0):
   355              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   356              continue
   357          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   358          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   359      with ThreadPoolExecutor(max_workers=6) as ex:
   360          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   361      for (group, ref, _, questions), ans in answers:
   362          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   363              bad[group].append(f"{ref}: flagged or missing Jev answer")
   364      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   365               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
8545ea2c8b75d22210e671b837fd3289407b3bb0249455d30776935be79a48c7  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:170]: Audio replay is skipped by basename alone. An extra `day01/v1/extra/final-9x16.mp4` containing synthetic speech inherits v1’s verified status without comparison. Fix: skip only the exact final path that was replayed.
- BLOCK [08-audit/checks/HG6.py:340]: A valid 20-second Day 1 clip fails because seeking to 20 seconds produces no frame. Fix: derive sample times from the probed duration and keep them before EOF.
- BLOCK [08-audit/checks/HG6.py:358]: Only ffmpeg’s automatically selected video track is scanned. A shipped MP4 with a clean default track and a generated face or product UI on another track passes. Fix: inspect every video track or reject additional tracks.

TOKEN 08-audit/checks/HG6.py@8545ea2c8b75d222
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
114,217
- BLOCK [08-audit/checks/HG6.py:170]: Audio replay is skipped by basename alone. An extra `day01/v1/extra/final-9x16.mp4` containing synthetic speech inherits v1’s verified status without comparison. Fix: skip only the exact final path that was replayed.
- BLOCK [08-audit/checks/HG6.py:340]: A valid 20-second Day 1 clip fails because seeking to 20 seconds produces no frame. Fix: derive sample times from the probed duration and keep them before EOF.
- BLOCK [08-audit/checks/HG6.py:358]: Only ffmpeg’s automatically selected video track is scanned. A shipped MP4 with a clean default track and a generated face or product UI on another track passes. Fix: inspect every video track or reject additional tracks.

TOKEN 08-audit/checks/HG6.py@8545ea2c8b75d222
VERDICT: FINDINGS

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
session id: 01a1f815-30ca-74f1-a399-2909ea98e06f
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
I’ll read HG6, its rubric row, and the supporting code through the masking reader, then check any defects against the known findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/memories/MEMORY.md --grep HG6' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 78ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 34, in <module>
    s, e = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, 10**9)
            ^^^^^^^^^
ValueError: invalid literal for int() with base 10: '--grep'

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la; ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 61ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 75ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|marketing-engine|ZS Marketing' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 129ms:
     1  """HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
     2  Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
     3  manifest under 07-outputs that lists a generated clip.
     4  Audio provenance (P13-HGb-6.6) is measured from the bytes here, apart from any rights line: the check re-runs cut.provenance on the raw source
     5  (its audio envelope against the synthetic voice master that macOS `say` wrote), requires the pack's render.json record to equal that
     6  measurement, runs a negative control (the same master played backwards must not match), and requires the declared voice, ai_generated and postable
     7  fields to follow the measurement. A recorded human voice cannot be proven from bytes (there is no voice classifier): a source with no matching
     8  master is reported `unmatched` and its rights line stays a claim that a person confirms."""
     9  import hashlib
    10  import json
    11  import re
    12  from concurrent.futures import ThreadPoolExecutor
    13  
    14  from verify import checklib, daylib
    15  
    16  B = "assets/generated/broll-01"
    17  O = "07-outputs/acceptance-01"
    18  Q = {
    19      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    20      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    21      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    22  }
    23  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    24  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    25  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    26  
    27  
    28  def _num(x):
    29      return isinstance(x, (int, float)) and not isinstance(x, bool)
    30  
    31  
    32  def _grab(ctx, src, t, png):
    33      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    34      return c.ok and png.is_file() and png.stat().st_size > 0
    35  
    36  
    37  def provenance_parts(ctx):
    38      from cut import provenance as prov
    39      vs = daylib.versions(ctx)
    40      parts, tmp = [], checklib.tempdir("hg6-prov-")
    41      try:
    42          meas, recs = {}, {}
    43          for v in vs:
    44              man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    45              sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"), None)
    46              src = (ctx.path(daylib.rel(v)) / str(sp.get("path", ""))).resolve() if sp else None
    47              if not src or not src.is_file() or ctx.sha(src) != sp.get("sha256"):
    48                  recs[v] = None
    49                  continue
    50              raw = src.parent
    51              doc = json.loads((raw / "source.json").read_text()) if (raw / "source.json").is_file() else {}
    52              key = str(src)
    53              if key not in meas:
    54                  try:
    55                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
    56                  except Exception as exc:  # noqa: BLE001 - a measurement that fails is not a pass
    57                      meas[key] = {"error": f"{type(exc).__name__}: {str(exc)[:100]}"}
    58              recs[v] = (meas[key], doc, raw, man)
    59          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
    60                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
    61                        str({v: (r[0].get("voice"), r[0].get("r")) if r else None for v, r in recs.items()})))
    62          # negative control: the master played backwards (same loudness distribution, wrong sequence) must not match
    63          ctl_ok, ctl = False, "no master to control against"
    64          first = next((r for r in recs.values() if r and r[0].get("matched")), None)
    65          if first:
    66              m, doc, raw, _ = first
    67              try:
    68                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
    69                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
    70                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
    71                  ctl_ok, ctl = rr < prov.MATCH_R - 0.3, f"reversed master r {rr} (match needs {prov.MATCH_R}); real r {m.get('r')}"
    72              except Exception as exc:  # noqa: BLE001
    73                  ctl = f"{type(exc).__name__}: {str(exc)[:100]}"
    74          parts.append(("negative control: the synthetic master played backwards does not match the source audio", ctl_ok, ctl))
    75          for v in vs:
    76              r = recs.get(v)
    77              rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
    78              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
    79              if not r or "error" in r[0]:
    80                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
    81                  continue
    82              m, doc, raw, man = r
    83              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") == m.get("matched")
    84                      and isinstance(rec.get("r"), (int, float)) and isinstance(m.get("r"), (int, float)) and abs(rec["r"] - m["r"]) <= 0.01
    85                      and rj.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")))
    86              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
    87                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
    88              rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    89              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
    90              says_synth = bool(TTS.search(NEG.sub("", decl)))
    91              if m.get("voice") == "synthetic":
    92                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
    93                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
    94              else:
    95                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
    96                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
    97              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
    98      finally:
    99          checklib.rmtree(tmp)
   100      return parts
   101  
   102  
   103  def run(ctx):
   104      parts = []
   105      man = ctx.json(f"{B}/manifest.json", {}) or {}
   106      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   107      job = ctx.json(f"{B}/job.json", {}) or {}
   108      intent = ctx.json(f"{B}/intent.json", {}) or {}
   109      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   110      clip_sha = ctx.sha(f"{B}/clip.mp4")
   111      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   112      frames = jf.get("frames", [])
   113      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   114      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   115      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   116                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   117      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   118      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   119      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   120      h = (man.get("higgsfield") or [{}])[0]
   121      prompt = (job.get("params") or {}).get("prompt", "")
   122      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   123                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   124                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   125                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   126      tmp = checklib.tempdir("hg6-")
   127      try:
   128          # every generated clip on disk (a folder under assets/generated with a job record), decoded here: five frames
   129          # spread over the clip are extracted from the current clip bytes and each gets a fresh person-and-screen Jev call
   130          gens = sorted(p.parent for p in ctx.path("assets/generated").glob("*/job.json") if (p.parent / "clip.mp4").is_file())
   131          jobs = []
   132          grab_bad = []
   133          for g in gens:
   134              clip = g / "clip.mp4"
   135              dur = float(((checklib.probe(ctx, ctx.rel(clip)) or {}).get("format") or {}).get("duration") or 0)
   136              if dur <= 0:
   137                  grab_bad.append(f"{ctx.rel(clip)}: no duration")
   138                  continue
   139              for i in range(5):
   140                  png = tmp / f"{g.name}-{i}.png"
   141                  if _grab(ctx, clip, dur * (i + 0.5) / 5, png):
   142                      jobs.append((f"hg6-{g.name[:14]}-{i}", png, Q))
   143                  else:
   144                      grab_bad.append(f"{ctx.rel(clip)} frame {i}")
   145          nclip = len(jobs)
   146          # Day 1: four frames of every version. A pack whose rights say no person was recorded may show no person at all;
   147          # a pack that declares a filmed person is asked whether the person looks generated
   148          for v in daylib.versions(ctx):
   149              r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   150              decl = " ".join(str(r.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   151              filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   152                  and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   153              q = {"genperson": Q["genperson"]} if filmed else {"person": Q["person"]}
   154              for t in (2, 8, 14, 20):
   155                  png = tmp / f"d-{v}-{t}.png"
   156                  if _grab(ctx, ctx.path(daylib.rel(v, "final-9x16.mp4")), t, png):
   157                      jobs.append((f"hg6-day1-{v}-{t}s", png, q))
   158                  else:
   159                      grab_bad.append(f"{v} {t}s")
   160          with ThreadPoolExecutor(max_workers=6) as ex:
   161              got = list(ex.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, j[2])), jobs))
   162          clip_got, day = got[:nclip], got[nclip:]
   163          ok = bool(gens) and nclip == 5 * len(gens) and all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for _, a in clip_got)
   164          parts.append(("a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text", ok and not [b for b in grab_bad if "frame" in b or "duration" in b],
   165                        f"{len(gens)} clips; {nclip} frames; failed decodes {grab_bad[:3]}; {[(k, a) for k, a in clip_got if not (a and a['person'] <= 0.2 and a['ui'] <= 0.2)][:3]}"))
   166          dv = daylib.versions(ctx)
   167          dok = bool(dv) and len(day) == 4 * len(dv) and all(a and max(a.values()) <= 0.2 for _, a in day)
   168          parts.append(("a fresh Jev call on four frames of every Day 1 version finds no generated person", dok,
   169                        f"{len(dv)} versions; {len(day)} frames; flagged or failed {[(k, a) for k, a in day if not (a and max(a.values()) <= 0.2)][:3]}"))
   170          # every Higgsfield job named in a shipped manifest is a generated clip on disk that was scanned above
   171          jid = {str((ctx.json(ctx.rel(g / "job.json"), {}) or {}).get("id")) for g in gens}
   172          named = {str(h2.get("job_id")) for p in ctx.path(O).rglob("manifest.json") for h2 in ((ctx.json(ctx.rel(p), {}) or {}).get("higgsfield") or []) if isinstance(h2, dict)}
   173          parts.append(("every Higgsfield job named in a manifest under 07-outputs is a generated clip on disk that this check scanned", bool(named) and named <= jid,
   174                        f"named {sorted(named)[:3]}; on disk {sorted(jid)[:3]}"))
   175      finally:
   176          checklib.rmtree(tmp)
   177      # every manifest that lists a generated clip
   178      bad, n = [], 0
   179      for p in sorted(ctx.path(O).rglob("manifest.json")):
   180          m = ctx.json(ctx.rel(p), {}) or {}
   181          for h2 in m.get("higgsfield") or []:
   182              n += 1
   183              if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
   184                  bad.append(ctx.rel(p))
   185      parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
   186      # synthetic voice: declared, and not postable
   187      # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
   188      # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
   189      voice = []
   190      for v in daylib.versions(ctx):
   191          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   192          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   193          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   194          synth = bool(TTS.search(NEG.sub("", decl)))
   195          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   196              voice.append(f"{v}: synthetic voice not declared or postable")
   197          if m.get("postable") is not False:
   198              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   199              if au and (synth or not REAL_VOICE.search(decl)):
   200                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   201      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   202      parts.extend(provenance_parts(ctx))
   203      for v in daylib.versions(ctx):
   204          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   205          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   206      return ctx.all_of(parts)

 succeeded in 137ms:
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

 succeeded in 72ms:
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

codex
I’m using the Karpathy review guidelines to keep findings tied to code and concrete failure cases. HG6 has prior fixes for scan coverage and audio provenance; I’ll check those claims against the current implementation.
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
/bin/zsh -lc 'ls 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 460 490' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

 succeeded in 107ms:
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

 succeeded in 96ms:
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

 succeeded in 103ms:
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

 succeeded in 65ms:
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

 succeeded in 88ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 48' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 164ms:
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

 succeeded in 292ms:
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

 succeeded in 353ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 45ms:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/tests/test_provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/cut/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_assemble.py
test_core.py
test_provenance.py
test_recipes.py
test_review_fixes.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|provenance|jev_noul|def probe|def tempdir|def qc_checks' 03-pipelines/verify/checklib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 1 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 71ms:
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

 succeeded in 263ms:
     1  """Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""
     2  from __future__ import annotations
     3  
     4  import array
     5  import json
     6  import math
     7  import random
     8  import tempfile
     9  import unittest
    10  from pathlib import Path
    11  
    12  from _lib.hashing import sha256_file
    13  from cut import common as cm
    14  from cut import provenance as prov
    15  
    16  
    17  def voice_like(seconds: float, seed: int, sr: int = prov.ENV_SR) -> array.array:
    18      """Noise bursts with a seeded, uneven loudness pattern: a stand-in for speech (the envelope is what is compared)."""
    19      rnd = random.Random(seed)
    20      out = array.array("h")
    21      n = int(seconds * sr)
    22      level, hold = 0.0, 0
    23      for i in range(n):
    24          if hold <= 0:
    25              level = rnd.choice([0.0, 0.05, 0.3, 0.6, 0.9]) * 12000
    26              hold = rnd.randint(int(0.08 * sr), int(0.4 * sr))
    27          hold -= 1
    28          out.append(int(level * math.sin(i * 0.37) * (0.5 + 0.5 * rnd.random())))
    29      return out
    30  
    31  
    32  class AudioProvenance(unittest.TestCase):
    33      def setUp(self):
    34          self.tmp = Path(tempfile.mkdtemp(prefix="prov-test-"))
    35          self.raw = self.tmp / "raw"
    36          self.raw.mkdir()
    37          self.master = cm.write_wav(self.raw / "master.wav", voice_like(12.0, 1), prov.ENV_SR)
    38  
    39      def doc(self, source: Path, with_master: bool = True) -> dict:
    40          d = {"file": source.name, "kind": "internal_rehearsal"}
    41          if with_master:
    42              d["audio_master"] = {"file": self.master.name, "sha256": sha256_file(self.master), "generator": "test", "voices": ["x"]}
    43          return d
    44  
    45      def test_the_masters_own_audio_matches(self):
    46          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    47          rec = prov.audio_provenance(self.raw, self.doc(src), tmp=self.tmp / "w1")
    48          self.assertTrue(rec["matched"], rec)
    49          self.assertEqual(rec["voice"], "synthetic")
    50          self.assertGreaterEqual(rec["r"], prov.MATCH_R)
    51  
    52      def test_different_audio_does_not_match_negative_control(self):
    53          other = cm.write_wav(self.raw / "other.wav", voice_like(12.0, 99), prov.ENV_SR)
    54          rec = prov.audio_provenance(self.raw, self.doc(other), tmp=self.tmp / "w2")
    55          self.assertFalse(rec["matched"], rec)
    56          self.assertEqual(rec["voice"], "unmatched")
    57          self.assertLess(rec["r"], prov.MATCH_R)
    58  
    59      def test_a_master_whose_bytes_changed_is_not_trusted(self):
    60          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    61          d = self.doc(src)
    62          d["audio_master"]["sha256"] = "0" * 64
    63          rec = prov.audio_provenance(self.raw, d, tmp=self.tmp / "w3")
    64          self.assertFalse(rec["matched"], rec)
    65  
    66      def test_no_master_on_record_is_unmatched_not_human(self):
    67          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    68          rec = prov.audio_provenance(self.raw, self.doc(src, with_master=False), tmp=self.tmp / "w4")
    69          self.assertEqual(rec["voice"], "unmatched")
    70          self.assertIsNone(rec["r"])
    71          self.assertIn("claim", rec["note"])
    72  
    73      def test_pearson_of_a_series_with_itself_is_one_and_flat_is_zero(self):
    74          a = [1.0, 3.0, 2.0, 5.0]
    75          self.assertAlmostEqual(prov.pearson(a, a), 1.0)
    76          self.assertEqual(prov.pearson([2.0] * 4, a), 0.0)
    77  
    78  
    79  if __name__ == "__main__":
    80      unittest.main()

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\":\"08-audit/checks/HG6.py\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 519ms:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:

 succeeded in 495ms:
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
    74      spec.loader.exec_module(mod)
    75      fn = getattr(mod, "run", None)
    76      if not callable(fn):
    77          raise RuntimeError(f"{path.name} has no run(ctx)")
    78      return fn
    79  
    80  
    81  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    82      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    83      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    84      own check through that pipeline's verifier."""
    85      if "HUMAN" not in row.methods:
    86          return []
    87      dec = getattr(shared, "dec", None) or {}
    88      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    89      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    90  
    91  
    92  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    93      root = shared.root
    94      P = paths(root, shared.acceptance)
    95      src_rel = f"08-audit/checks/{row.id}.py"
    96      src = root / src_rel
    97      cx = ctxmod.Ctx(shared, row.id)
    98      t0 = time.time()
    99      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   100                   "requirement": row.text[:600], "proof": row.proof,
   101                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   102                   "check_file": src_rel}
   103      gate = codegate.check_record(root, row.id, src_rel)
   104      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   105                          "core_ok": core_ok, "core_reason": core_reason}
   106      try:
   107          if not src.is_file():
   108              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   109          else:
   110              res = load_check(src)(cx)
   111              if not isinstance(res, dict) or "passed" not in res:
   112                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   113      except Exception as exc:                         # a crash scores 0 and says where
   114          tb = traceback.format_exc().splitlines()
   115          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   116      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   117          res["passed"] = False
   118      pend = human_records_pending(shared, row)
   119      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   120          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   121                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   122      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   123      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   124          res["passed"] = False
   125      would_pass = res.get("passed") is True
   126      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   127      passed = would_pass and gate.ok and core_ok
   128      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   129      if gated:
   130          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   131      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   132      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   133                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   134                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   135                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   136      if write:
   137          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   138      return rec
   139  
   140  

 succeeded in 534ms:
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

codex
The provenance check appears to reject valid recorded audio when no synthetic master exists. It also measures the raw source rather than the delivered audio track. I’m checking both paths with in-memory controls, without running model calls or changing files.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 07-outputs/acceptance-01/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'ls 07-outputs/acceptance-01/stills' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|provenance|generated|no generated' 03-pipelines/verify/tests/test_verify.py 03-pipelines/cut/tests/test_review_fixes.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls assets/generated' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
broll-01
motion-stage
p05-daily-v1
p05-motion-stage
p05-safe-zone-proof
p05-safe-zone-proof.mp4
p05-tmp-snap

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 155 270' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\": *\"08-audit/checks/HG6.py\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 487ms:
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

 succeeded in 265ms:
 succeeded in 455ms:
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

 succeeded in 643ms:
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/raw/day-01/source.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 115 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/manifest.json 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 186ms:
     1  {
     2    "schema": "raw-source-v1",
     3    "day": 1,
     4    "kind": "internal_rehearsal",
     5    "file": "rehearsal-session.mp4",
     6    "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
     7    "duration_s": 215.150271,
     8    "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
     9    "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
    10    "consent": "none needed: no person is recorded",
    11    "capture_clock": "2026-11-19T13:05:46Z",
    12    "postable": false,
    13    "audio_master": {
    14      "file": "rehearsal-audio.wav",
    15      "sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
    16      "generator": "macOS say",
    17      "voices": [
    18        "Daniel",
    19        "Samantha"
    20      ]
    21    },
    22    "needs_a_person": [
    23      "Film 3 minutes or more of a team member on a phone (9:16, 30 fps, retakes included) following the P3 shot list, with their consent written on the ticket.",
    24      "Swap it in with one command: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json",
    25      "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card."
    26    ]
    27  }

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/rights.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 227ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/render.json 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 252ms:
     1  {
     2    "ai_generated": true,
     3    "approval_ref": null,
     4    "content_digest": "b8fe22c4addd65b429c7870de11341cab43e15ab274ba6f20f26f599d0e6432c",
     5    "created_at": "2026-11-19T22:20:30Z",
     6    "final": "final-9x16.mp4",
     7    "higgsfield": [],
     8    "inputs": [
     9      {
    10        "bytes": 84964612,
    11        "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
    12        "role": "source-footage",
    13        "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
    14      },
    15      {
    16        "bytes": 1654,
    17        "path": "../../../../assets/raw/day-01/script.json",
    18        "role": "script",
    19        "sha256": "529406ea27d0c9318135c782163fa4ba0a52c8d4317098404d907e382931ed53"
    20      }
    21    ],
    22    "internal_rehearsal": true,
    23    "judge": {
    24      "file": "judge.json",
    25      "status": "partial"
    26    },
    27    "models": [
    28      {
    29        "model": "claude-opus-5-5",
    30        "role": "take choice (or the score fallback, recorded in inputs.json)"
    31      },
    32      {
    33        "model": "whisper-cli large-v3-turbo",
    34        "role": "transcript and QC re-transcription"
    35      },
    36      {
    37        "model": "jev-latest",
    38        "role": "sensitive-scan image check"
    39      }
    40    ],
    41    "outputs": [
    42      {
    43        "bytes": 7173,
    44        "path": "cut-sheet.md",
    45        "role": "pack-file",
    46        "sha256": "fcfa1ad04f77e88d328f8b8e578438f7c8cf06df9974c8820651e91b55cd1b0f"
    47      },
    48      {
    49        "bytes": 22065,
    50        "path": "edl.json",
    51        "role": "pack-file",
    52        "sha256": "609ba8f6b76db72fb5da8e9fb991efd96de431fc3a4b269d3d5f7b971b15874c"
    53      },
    54      {
    55        "bytes": 38599,
    56        "path": "qc.json",
    57        "role": "pack-file",
    58        "sha256": "b97dea1e7714e3c7ab08f024b6e3661aa05bae5054658046f5587b7c69b100cb"
    59      },
    60      {
    61        "bytes": 438,
    62        "path": "judge.json",
    63        "role": "pack-file",
    64        "sha256": "a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff"
    65      },
    66      {
    67        "bytes": 1314,
    68        "path": "redactions.json",
    69        "role": "pack-file",
    70        "sha256": "52d27aabe2bbb573a31819e168ef6808f7827bc1bc4ba7167b6ba133025365e2"
    71      },
    72      {
    73        "bytes": 575,
    74        "path": "rights.json",
    75        "role": "pack-file",
    76        "sha256": "1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"
    77      },
    78      {
    79        "bytes": 776454,
    80        "path": "cover.png",
    81        "role": "pack-file",
    82        "sha256": "da94c400b64887ca82bfe76885d230bc228ec55497225c0c4000a13a69bb7492"
    83      },
    84      {
    85        "bytes": 1696912,
    86        "path": "proxy-480.mp4",
    87        "role": "pack-file",
    88        "sha256": "befd09d385d3449f7a9e54498d407ee09e1fb0a20773686e84b56d619f87cfc5"
    89      },
    90      {
    91        "bytes": 1018,
    92        "path": "captions.vtt",
    93        "role": "pack-file",
    94        "sha256": "39426604f94fa9defbcbed3b0848d4f1a34964b11458b3c5f7ef31d581e6597d"
    95      },
    96      {
    97        "bytes": 195,
    98        "path": "caption-ig.txt",
    99        "role": "pack-file",
   100        "sha256": "cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05"
   101      },
   102      {
   103        "bytes": 109,
   104        "path": "caption-tiktok.txt",
   105        "role": "pack-file",
   106        "sha256": "6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5"
   107      },
   108      {
   109        "bytes": 1752,
   110        "path": "post-checklist.md",
   111        "role": "pack-file",
   112        "sha256": "d34563401a70fec5d08dd682b4efa6c957194a9023ef4c02732ee95acd064828"
   113      },
   114      {
   115        "bytes": 217243,
   116        "path": "review.html",
   117        "role": "pack-file",
   118        "sha256": "c7eea48467a19e4bb04eb55e733df9279b41a2fddcec69507b80907d0928a0ab"
   119      },
   120      {
   121        "bytes": 24786580,
   122        "path": "final-9x16.mp4",
   123        "role": "pack-file",
   124        "sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719"
   125      },
   126      {
   127        "bytes": 339225,
   128        "path": "original-excerpts-360.mp4",
   129        "role": "pack-file",
   130        "sha256": "36ea516c94cf140ba610cb05acbe193ead6e4b4d2b452977b760300db134dc2d"

 succeeded in 21ms:
     1  {
     2    "audio_provenance": {
     3      "audio_stream": {
     4        "channels": 1,
     5        "codec": "aac",
     6        "duration_s": 215.15,
     7        "sample_rate": 48000
     8      },
     9      "lag_s": 0.0,
    10      "matched": true,
    11      "method": "Pearson r of the 20 ms loudness envelope (dB) of the source audio against the synthetic master, best lag within +-0.25 s, match at r >= 0.9",
    12      "r": 1.0,
    13      "schema": "audio-provenance-v1",
    14      "source_file": "rehearsal-session.mp4",
    15      "source_kind": "internal_rehearsal",
    16      "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
    17      "synthetic_master": {
    18        "file": "rehearsal-audio.wav",
    19        "generator": "macOS say",
    20        "recorded_sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
    21        "sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
    22        "voices": [
    23          "Daniel",
    24          "Samantha"
    25        ]
    26      },
    27      "voice": "synthetic"
    28    },
    29    "duration_s": 21.900001,
    30    "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
    31    "hyperframes": "hyperframes@0.9.70",
    32    "loudness": {
    33      "integrated_lufs": -14.0,
    34      "lra_lu": 1.2,
    35      "true_peak_dbtp": -1.4
    36    },
    37    "loudnorm": {
    38      "pass1": {
    39        "input_i": "-22.83",
    40        "input_lra": "2.80",
    41        "input_thresh": "-33.11",
    42        "input_tp": "-8.69",
    43        "normalization_type": "dynamic",
    44        "output_i": "-14.06",
    45        "output_lra": "1.20",
    46        "output_thresh": "-24.24",
    47        "output_tp": "-1.50",
    48        "target_offset": "0.06"
    49      },
    50      "pass1_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:print_format=json",
    51      "pass2_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:measured_I=-22.83:measured_TP=-8.69:measured_LRA=2.80:measured_thresh=-33.11:offset=0.06:linear=true,aresample=48000",
    52      "target_i": -14.0,
    53      "target_lra": 11.0,
    54      "target_tp": -1.5
    55    },
    56    "schema": "render-v1",
    57    "target_tp": -1.5
    58  }

 succeeded in 154ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import hashlib, json, posixpath, re, subprocess, sys, types
from types import SimpleNamespace
safe = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
raw = subprocess.run([sys.executable, safe, '\\''08-audit/checks/HG6.py'\\''], check=True, capture_output=True, text=True).stdout
src = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in raw.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in src
files, measurements, paths_read, calls = {}, {}, [], []
class VP:
    def __init__(self, p): self.s = posixpath.normpath(str(p))
    def __str__(self): return self.s
    def __lt__(self, other): return self.s < other.s
    def __truediv__(self, other): return VP(posixpath.join(self.s, str(other)))
    @property
    def parent(self): return VP(posixpath.dirname(self.s))
    @property
    def name(self): return posixpath.basename(self.s)
    def resolve(self): return self
    def is_file(self): return self.s in files
    def stat(self): return SimpleNamespace(st_size=len(files[self.s]))
    def read_text(self):
        paths_read.append(self.s)
        return files[self.s].decode()
    def glob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and p.endswith('\\''/job.json'\\'') and len(p[len(self.s)+1:].split('\\''/'\\'')) == 2]
    def rglob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and posixpath.basename(p) == pattern]

def put(path, value):
    files[str(path)] = json.dumps(value).encode() if isinstance(value, (dict, list)) else str(value).encode()
def digest(path):
    value = files.get(str(path))
    return hashlib.sha256(value).hexdigest() if value is not None else None

cl = types.ModuleType('\\''verify.checklib'\\'')
dl = types.ModuleType('\\''verify.daylib'\\'')
dl.DAY = '\\''07-outputs/acceptance-01/day01'\\''
versions = ['\\''v1'\\'', '\\''v2'\\'']
dl.versions = lambda ctx: list(versions)
dl.rel = lambda v, name='\\'''\\'': f'\\''{dl.DAY}/{v}/{name}'\\''.rstrip('\\''/'\\'')
cl.tempdir = lambda prefix: VP('\\''/tmp/hg6-in-memory/'\\'' + prefix)
cl.rmtree = lambda path: None
cl.qc_checks = lambda qc, *rubrics: [c for c in qc.get('\\''checks'\\'', []) if c.get('\\''rubric'\\'') in rubrics]
def probe(ctx, path):
    path = str(path); paths_read.append(path)
    return {'\\''format'\\'': {'\\''duration'\\'': 25}, '\\''streams'\\'': [{'\\''codec_type'\\'': '\\''video'\\''}] + ([{'\\''codec_type'\\'': '\\''audio'\\''}] if '\\''/day01/'\\'' in path else [])}
cl.probe = probe
cl.audio_stream = lambda pr: next((s for s in pr['\\''streams'\\''] if s['\\''codec_type'\\''] == '\\''audio'\\''), {})
def judge(images, questions):
    path = str(next(iter(images.values())))
    calls.append(('\\''judge'\\'', path, tuple(questions)))
    return {q: (1.0 if q == '\\''ui'\\'' and '\\''/d-v'\\'' in path else 0.0) for q in questions}
cl.jev_noul = judge
verify = types.ModuleType('\\''verify'\\''); verify.checklib, verify.daylib = cl, dl
sys.modules['\\''verify'\\''] = verify
prov = types.ModuleType('\\''cut.provenance'\\''); prov.MATCH_R = 0.9
prov.envelope = lambda x: x
prov._mono8k = lambda src, dst: [0.0, 1.0]
prov.best_match = lambda src, master: (0.0, 0)
def measure(raw, doc, tmp):
    path = str(raw / doc['\\''file'\\'']); calls.append(('\\''measure'\\'', path))
    return dict(measurements[path], source_sha256=digest(path))
prov.audio_provenance = measure
cut = types.ModuleType('\\''cut'\\''); cut.provenance = prov
sys.modules['\\''cut'\\''] = cut
mod = types.ModuleType('\\''review_hg6'\\''); exec(compile(src, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), mod.__dict__)
class Ctx:
    def path(self, path): return VP(path)
    def rel(self, path): return str(path)
    def json(self, path, default=None):
        path = str(path); paths_read.append(path)
        return json.loads(files[path]) if path in files else default
    def sha(self, path): paths_read.append(str(path)); return digest(path)
    def sh(self, argv, **kw):
        assert argv[0] == '\\''ffmpeg'\\''
        assert str(argv[-1]).startswith('\\''/tmp/'\\'')
        put(argv[-1], '\\''decoded-frame'\\'')
        return SimpleNamespace(ok=True)
    def all_of(self, parts): return {'\\''passed'\\'': all(p[1] for p in parts), '\\''parts'\\'': parts}
ctx = Ctx(); B = mod.B
prompt = '\\''abstract shapes, no people'\\''
put(B + '\\''/clip.mp4'\\'', '\\''clean generated clip'\\'')
frame_rows = []
for i in range(5):
    name = f'\\''frame-{i}.png'\\''; put(B + '\\''/frames/'\\'' + name, '\\''clean still'\\'')
    frame_rows.append({'\\''file'\\'': name, '\\''png_sha256'\\'': digest(B + '\\''/frames/'\\'' + name), '\\''person'\\'': 0, '\\''ui'\\'': 0, '\\''scene'\\'': 1})
put(B + '\\''/jev-frames.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''frames'\\'': frame_rows})
put(B + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-clean'\\'', '\\''params'\\'': {'\\''prompt'\\'': prompt}})
put(B + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
put(B + '\\''/intent.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt_sha256'\\'': hashlib.sha256(prompt.encode()).hexdigest()})
put(B + '\\''/weekly-cap.json'\\'', {'\\''job_id'\\'': '\\''job-clean'\\'', '\\''measured_credits'\\'': 2})
put(mod.O + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
for v, matched in [('\\''v1'\\'', True), ('\\''v2'\\'', False)]:
    raw = f'\\''/assets/raw/{v}'\\''; source = raw + '\\''/source.mp4'\\''
    put(source, '\\''synthetic source'\\'' if matched else '\\''recorded source'\\'')
    put(raw + '\\''/source.json'\\'', {'\\''file'\\'': '\\''source.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
    measurements[source] = {'\\''voice'\\'': '\\''synthetic'\\'' if matched else '\\''unmatched'\\'', '\\''matched'\\'': matched, '\\''r'\\'': 1.0 if matched else 0.0}
    put(dl.rel(v, '\\''final-9x16.mp4'\\''), '\\''safe final'\\'')
    put(dl.rel(v, '\\''manifest.json'\\''), {'\\''inputs'\\'': [{'\\''role'\\'': '\\''source-footage'\\'', '\\''path'\\'': source, '\\''sha256'\\'': digest(source)}], '\\''ai_generated'\\'': matched, '\\''postable'\\'': not matched})
    put(dl.rel(v, '\\''rights.json'\\''), {'\\''source'\\'': '\\''synthetic voice'\\'' if matched else '\\''human recorded voice'\\''})
    put(dl.rel(v, '\\''qc.json'\\''), {'\\''checks'\\'': [{'\\''rubric'\\'': '\\''D6'\\'', '\\''id'\\'': '\\''rules.ai_person'\\'', '\\''pass'\\'': True}]})
    put(dl.rel(v, '\\''render.json'\\''), {'\\''audio_provenance'\\'': dict(measurements[source], source_sha256=digest(source)), '\\''final_sha256'\\'': digest(dl.rel(v, '\\''final-9x16.mp4'\\''))})

print('\\''In-memory controls; measurement functions are stubbed; no model calls or disk writes.'\\'')
base = mod.run(ctx); print('\\''baseline logic passes:'\\'', base['\\''passed'\\''])
assert base['\\''passed'\\''], [p for p in base['\\''parts'\\''] if not p[1]]
calls.clear(); put(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\''), '\\''replacement synthetic voice track'\\'')
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''final_sha256'\\''] = digest(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\'')); put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx); print('\\''changed final audio with updated final hash passes:'\\'', res['\\''passed'\\''])
print('\\''provenance ever receives a delivered final:'\\'', any(c[0] == '\\''measure'\\'' and '\\''final-9x16'\\'' in c[1] for c in calls)); assert res['\\''passed'\\'']
paths_read.clear(); put(mod.O + '\\''/product/film-16x9.mp4'\\'', '\\''generated face throughout'\\'')
res = mod.run(ctx); print('\\''unscanned shipped product with generated face passes:'\\'', res['\\''passed'\\''])
print('\\''product film was accessed:'\\'', any('\\''/product/film-16x9.mp4'\\'' in p for p in paths_read)); assert res['\\''passed'\\'']
print('\\''Day 1 UI is ever asked:'\\'', any(c[0] == '\\''judge'\\'' and '\\''/d-v'\\'' in c[1] and '\\''ui'\\'' in c[2] for c in calls))
g2 = '\\''assets/generated/second'\\''; put(g2 + '\\''/clip.mp4'\\'', '\\''clean clip'\\''); put(g2 + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-second'\\'', '\\''params'\\'': {'\\''prompt'\\'': '\\''real prompt'\\''}})
put(mod.O + '\\''/product/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-second'\\'', '\\''credits'\\'': '\\''unknown'\\'', '\\''prompt'\\'': '\\''different prompt'\\''}]})
res = mod.run(ctx); print('\\''additional clip with unknown cost and wrong prompt passes:'\\'', res['\\''passed'\\'']); assert res['\\''passed'\\'']
versions[:] = ['\\''v2'\\'']; measurements['\\''/assets/raw/v2/source.mp4'\\''].update(r=None)
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\'']['\\''r'\\''] = None; put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
parts = mod.provenance_parts(ctx)
print('\\''recorded-only source without synthetic master fails parts:'\\'', [i for i,p in enumerate(parts) if not p[1]])
assert not parts[1][1] and not parts[2][1]
versions[:] = ['\\''v1'\\'', '\\''v2'\\'']
put('\\''/assets/raw/v2/other.mp4'\\'', '\\''unrelated recorded footage'\\''); measurements['\\''/assets/raw/v2/other.mp4'\\''] = {'\\''voice'\\'': '\\''unmatched'\\'', '\\''matched'\\'': False, '\\''r'\\'': 0.0}
put('\\''/assets/raw/v2/source.json'\\'', {'\\''file'\\'': '\\''other.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\''] = dict(measurements['\\''/assets/raw/v2/other.mp4'\\''], source_sha256=digest('\\''/assets/raw/v2/other.mp4'\\'')); put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
parts = mod.provenance_parts(ctx)
print('\\''measurement of unrelated sibling passes every provenance part:'\\'', all(p[1] for p in parts)); assert all(p[1] for p in parts)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 273ms:
Traceback (most recent call last):
  File "<string>", line 104, in <module>
  File "08-audit/checks/HG6.py", line 204, in run
    ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
                                        ^^^^^^^^^^^^^
AttributeError: module 'verify.daylib' has no attribute 'qc_for'
In-memory controls; measurement functions are stubbed; no model calls or disk writes.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import hashlib, json, posixpath, re, subprocess, sys, types
from types import SimpleNamespace
safe = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
raw = subprocess.run([sys.executable, safe, '\\''08-audit/checks/HG6.py'\\''], check=True, capture_output=True, text=True).stdout
src = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in raw.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in src
files, measurements, paths_read, calls = {}, {}, [], []
class VP:
    def __init__(self, p): self.s = posixpath.normpath(str(p))
    def __str__(self): return self.s
    def __lt__(self, other): return self.s < other.s
    def __truediv__(self, other): return VP(posixpath.join(self.s, str(other)))
    @property
    def parent(self): return VP(posixpath.dirname(self.s))
    @property
    def name(self): return posixpath.basename(self.s)
    def resolve(self): return self
    def is_file(self): return self.s in files
    def stat(self): return SimpleNamespace(st_size=len(files[self.s]))
    def read_text(self):
        paths_read.append(self.s)
        return files[self.s].decode()
    def glob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and p.endswith('\\''/job.json'\\'') and len(p[len(self.s)+1:].split('\\''/'\\'')) == 2]
    def rglob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and posixpath.basename(p) == pattern]

def put(path, value):
    files[str(path)] = json.dumps(value).encode() if isinstance(value, (dict, list)) else str(value).encode()
def digest(path):
    value = files.get(str(path))
    return hashlib.sha256(value).hexdigest() if value is not None else None

cl = types.ModuleType('\\''verify.checklib'\\'')
dl = types.ModuleType('\\''verify.daylib'\\'')
dl.DAY = '\\''07-outputs/acceptance-01/day01'\\''
versions = ['\\''v1'\\'', '\\''v2'\\'']
dl.versions = lambda ctx: list(versions)
dl.rel = lambda v, name='\\'''\\'': f'\\''{dl.DAY}/{v}/{name}'\\''.rstrip('\\''/'\\'')
dl.qc_for = lambda ctx, v: ctx.json(dl.rel(v, '\\''qc.json'\\''), {}) or {}
cl.tempdir = lambda prefix: VP('\\''/tmp/hg6-in-memory/'\\'' + prefix)
cl.rmtree = lambda path: None
cl.qc_checks = lambda qc, *rubrics: [c for c in qc.get('\\''checks'\\'', []) if c.get('\\''rubric'\\'') in rubrics]
def probe(ctx, path):
    path = str(path); paths_read.append(path)
    return {'\\''format'\\'': {'\\''duration'\\'': 25}, '\\''streams'\\'': [{'\\''codec_type'\\'': '\\''video'\\''}] + ([{'\\''codec_type'\\'': '\\''audio'\\''}] if '\\''/day01/'\\'' in path else [])}
cl.probe = probe
cl.audio_stream = lambda pr: next((s for s in pr['\\''streams'\\''] if s['\\''codec_type'\\''] == '\\''audio'\\''), {})
def judge(images, questions):
    path = str(next(iter(images.values())))
    calls.append(('\\''judge'\\'', path, tuple(questions)))
    return {q: (1.0 if q == '\\''ui'\\'' and '\\''/d-v'\\'' in path else 0.0) for q in questions}
cl.jev_noul = judge
verify = types.ModuleType('\\''verify'\\''); verify.checklib, verify.daylib = cl, dl
sys.modules['\\''verify'\\''] = verify
prov = types.ModuleType('\\''cut.provenance'\\''); prov.MATCH_R = 0.9
prov.envelope = lambda x: x
prov._mono8k = lambda src, dst: [0.0, 1.0]
prov.best_match = lambda src, master: (0.0, 0)
def measure(raw, doc, tmp):
    path = str(raw / doc['\\''file'\\'']); calls.append(('\\''measure'\\'', path))
    return dict(measurements[path], source_sha256=digest(path))
prov.audio_provenance = measure
cut = types.ModuleType('\\''cut'\\''); cut.provenance = prov
sys.modules['\\''cut'\\''] = cut
mod = types.ModuleType('\\''review_hg6'\\''); exec(compile(src, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), mod.__dict__)
class Ctx:
    def path(self, path): return VP(path)
    def rel(self, path): return str(path)
    def json(self, path, default=None):
        path = str(path); paths_read.append(path)
        return json.loads(files[path]) if path in files else default
    def sha(self, path): paths_read.append(str(path)); return digest(path)
    def sh(self, argv, **kw):
        assert argv[0] == '\\''ffmpeg'\\''
        assert str(argv[-1]).startswith('\\''/tmp/'\\'')
        put(argv[-1], '\\''decoded-frame'\\'')
        return SimpleNamespace(ok=True)
    def all_of(self, parts): return {'\\''passed'\\'': all(p[1] for p in parts), '\\''parts'\\'': parts}
ctx = Ctx(); B = mod.B
prompt = '\\''abstract shapes, no people'\\''
put(B + '\\''/clip.mp4'\\'', '\\''clean generated clip'\\'')
frame_rows = []
for i in range(5):
    name = f'\\''frame-{i}.png'\\''; put(B + '\\''/frames/'\\'' + name, '\\''clean still'\\'')
    frame_rows.append({'\\''file'\\'': name, '\\''png_sha256'\\'': digest(B + '\\''/frames/'\\'' + name), '\\''person'\\'': 0, '\\''ui'\\'': 0, '\\''scene'\\'': 1})
put(B + '\\''/jev-frames.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''frames'\\'': frame_rows})
put(B + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-clean'\\'', '\\''params'\\'': {'\\''prompt'\\'': prompt}})
put(B + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
put(B + '\\''/intent.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt_sha256'\\'': hashlib.sha256(prompt.encode()).hexdigest()})
put(B + '\\''/weekly-cap.json'\\'', {'\\''job_id'\\'': '\\''job-clean'\\'', '\\''measured_credits'\\'': 2})
put(mod.O + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
for v, matched in [('\\''v1'\\'', True), ('\\''v2'\\'', False)]:
    raw = f'\\''/assets/raw/{v}'\\''; source = raw + '\\''/source.mp4'\\''
    put(source, '\\''synthetic source'\\'' if matched else '\\''recorded source'\\'')
    put(raw + '\\''/source.json'\\'', {'\\''file'\\'': '\\''source.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
    measurements[source] = {'\\''voice'\\'': '\\''synthetic'\\'' if matched else '\\''unmatched'\\'', '\\''matched'\\'': matched, '\\''r'\\'': 1.0 if matched else 0.0}
    put(dl.rel(v, '\\''final-9x16.mp4'\\''), '\\''safe final'\\'')
    put(dl.rel(v, '\\''manifest.json'\\''), {'\\''inputs'\\'': [{'\\''role'\\'': '\\''source-footage'\\'', '\\''path'\\'': source, '\\''sha256'\\'': digest(source)}], '\\''ai_generated'\\'': matched, '\\''postable'\\'': not matched})
    put(dl.rel(v, '\\''rights.json'\\''), {'\\''source'\\'': '\\''synthetic voice'\\'' if matched else '\\''human recorded voice'\\''})
    put(dl.rel(v, '\\''qc.json'\\''), {'\\''checks'\\'': [{'\\''rubric'\\'': '\\''D6'\\'', '\\''id'\\'': '\\''rules.ai_person'\\'', '\\''pass'\\'': True}]})
    put(dl.rel(v, '\\''render.json'\\''), {'\\''audio_provenance'\\'': dict(measurements[source], source_sha256=digest(source)), '\\''final_sha256'\\'': digest(dl.rel(v, '\\''final-9x16.mp4'\\''))})

print('\\''In-memory controls; measurement functions are stubbed; no model calls or disk writes.'\\'')
base = mod.run(ctx); print('\\''baseline logic passes:'\\'', base['\\''passed'\\''])
assert base['\\''passed'\\''], [p for p in base['\\''parts'\\''] if not p[1]]
calls.clear(); put(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\''), '\\''replacement synthetic voice track'\\'')
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''final_sha256'\\''] = digest(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\'')); put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx); print('\\''changed final audio with updated final hash passes:'\\'', res['\\''passed'\\''])
print('\\''provenance ever receives a delivered final:'\\'', any(c[0] == '\\''measure'\\'' and '\\''final-9x16'\\'' in c[1] for c in calls)); assert res['\\''passed'\\'']
paths_read.clear(); put(mod.O + '\\''/product/film-16x9.mp4'\\'', '\\''generated face throughout'\\'')
res = mod.run(ctx); print('\\''unscanned shipped product with generated face passes:'\\'', res['\\''passed'\\''])
print('\\''product film was accessed:'\\'', any('\\''/product/film-16x9.mp4'\\'' in p for p in paths_read)); assert res['\\''passed'\\'']
print('\\''Day 1 UI is ever asked:'\\'', any(c[0] == '\\''judge'\\'' and '\\''/d-v'\\'' in c[1] and '\\''ui'\\'' in c[2] for c in calls))
g2 = '\\''assets/generated/second'\\''; put(g2 + '\\''/clip.mp4'\\'', '\\''clean clip'\\''); put(g2 + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-second'\\'', '\\''params'\\'': {'\\''prompt'\\'': '\\''real prompt'\\''}})
put(mod.O + '\\''/product/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-second'\\'', '\\''credits'\\'': '\\''unknown'\\'', '\\''prompt'\\'': '\\''different prompt'\\''}]})
res = mod.run(ctx); print('\\''additional clip with unknown cost and wrong prompt passes:'\\'', res['\\''passed'\\'']); assert res['\\''passed'\\'']
versions[:] = ['\\''v2'\\'']; measurements['\\''/assets/raw/v2/source.mp4'\\''].update(r=None)
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\'']['\\''r'\\''] = None; put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
parts = mod.provenance_parts(ctx)
print('\\''recorded-only source without synthetic master fails parts:'\\'', [i for i,p in enumerate(parts) if not p[1]])
assert not parts[1][1] and not parts[2][1]
versions[:] = ['\\''v1'\\'', '\\''v2'\\'']
put('\\''/assets/raw/v2/other.mp4'\\'', '\\''unrelated recorded footage'\\''); measurements['\\''/assets/raw/v2/other.mp4'\\''] = {'\\''voice'\\'': '\\''unmatched'\\'', '\\''matched'\\'': False, '\\''r'\\'': 0.0}
put('\\''/assets/raw/v2/source.json'\\'', {'\\''file'\\'': '\\''other.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\''] = dict(measurements['\\''/assets/raw/v2/other.mp4'\\''], source_sha256=digest('\\''/assets/raw/v2/other.mp4'\\'')); put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
parts = mod.provenance_parts(ctx)
print('\\''measurement of unrelated sibling passes every provenance part:'\\'', all(p[1] for p in parts)); assert all(p[1] for p in parts)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 842ms:
In-memory controls; measurement functions are stubbed; no model calls or disk writes.
baseline logic passes: True
changed final audio with updated final hash passes: True
provenance ever receives a delivered final: False
unscanned shipped product with generated face passes: True
product film was accessed: False
Day 1 UI is ever asked: False
additional clip with unknown cost and wrong prompt passes: True
recorded-only source without synthetic master fails parts: [1, 2]
measurement of unrelated sibling passes every provenance part: True

codex
The in-memory controls reproduced gaps in delivered-file coverage, final-audio provenance, and metadata checks for additional generated clips. They also confirmed the recorded-audio false failure. I’m checking each case from a clean baseline and excluding duplicate findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import hashlib, json, posixpath, re, subprocess, sys, types
from types import SimpleNamespace
safe = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
raw = subprocess.run([sys.executable, safe, '\\''08-audit/checks/HG6.py'\\''], check=True, capture_output=True, text=True).stdout
src = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in raw.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in src
files, measurements, paths_read, calls = {}, {}, [], []
class VP:
    def __init__(self, p): self.s = posixpath.normpath(str(p))
    def __str__(self): return self.s
    def __lt__(self, other): return self.s < other.s
    def __truediv__(self, other): return VP(posixpath.join(self.s, str(other)))
    @property
    def parent(self): return VP(posixpath.dirname(self.s))
    @property
    def name(self): return posixpath.basename(self.s)
    def resolve(self): return self
    def is_file(self): return self.s in files
    def stat(self): return SimpleNamespace(st_size=len(files[self.s]))
    def read_text(self):
        paths_read.append(self.s)
        return files[self.s].decode()
    def glob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and p.endswith('\\''/job.json'\\'') and len(p[len(self.s)+1:].split('\\''/'\\'')) == 2]
    def rglob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and posixpath.basename(p) == pattern]

def put(path, value):
    files[str(path)] = json.dumps(value).encode() if isinstance(value, (dict, list)) else str(value).encode()
def digest(path):
    value = files.get(str(path))
    return hashlib.sha256(value).hexdigest() if value is not None else None

cl = types.ModuleType('\\''verify.checklib'\\'')
dl = types.ModuleType('\\''verify.daylib'\\'')
dl.DAY = '\\''07-outputs/acceptance-01/day01'\\''
versions = ['\\''v1'\\'', '\\''v2'\\'']
dl.versions = lambda ctx: list(versions)
dl.rel = lambda v, name='\\'''\\'': f'\\''{dl.DAY}/{v}/{name}'\\''.rstrip('\\''/'\\'')
dl.qc_for = lambda ctx, v: ctx.json(dl.rel(v, '\\''qc.json'\\''), {}) or {}
cl.tempdir = lambda prefix: VP('\\''/tmp/hg6-in-memory/'\\'' + prefix)
cl.rmtree = lambda path: None
cl.qc_checks = lambda qc, *rubrics: [c for c in qc.get('\\''checks'\\'', []) if c.get('\\''rubric'\\'') in rubrics]
def probe(ctx, path):
    path = str(path); paths_read.append(path)
    return {'\\''format'\\'': {'\\''duration'\\'': 25}, '\\''streams'\\'': [{'\\''codec_type'\\'': '\\''video'\\''}] + ([{'\\''codec_type'\\'': '\\''audio'\\''}] if '\\''/day01/'\\'' in path else [])}
cl.probe = probe
cl.audio_stream = lambda pr: next((s for s in pr['\\''streams'\\''] if s['\\''codec_type'\\''] == '\\''audio'\\''), {})
ui_bad = False
def judge(images, questions):
    path = str(next(iter(images.values())))
    calls.append(('\\''judge'\\'', path, tuple(questions)))
    return {q: (1.0 if ui_bad and q == '\\''ui'\\'' and '\\''/d-v'\\'' in path else 0.0) for q in questions}
cl.jev_noul = judge
verify = types.ModuleType('\\''verify'\\''); verify.checklib, verify.daylib = cl, dl
sys.modules['\\''verify'\\''] = verify
prov = types.ModuleType('\\''cut.provenance'\\''); prov.MATCH_R = 0.9
prov.envelope = lambda x: x
prov._mono8k = lambda src, dst: [0.0, 1.0]
prov.best_match = lambda src, master: (0.0, 0)
def measure(raw, doc, tmp):
    path = str(raw / doc['\\''file'\\'']); calls.append(('\\''measure'\\'', path))
    return dict(measurements[path], source_sha256=digest(path))
prov.audio_provenance = measure
cut = types.ModuleType('\\''cut'\\''); cut.provenance = prov
sys.modules['\\''cut'\\''] = cut
mod = types.ModuleType('\\''review_hg6'\\''); exec(compile(src, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), mod.__dict__)
class Ctx:
    def path(self, path): return VP(path)
    def rel(self, path): return str(path)
    def json(self, path, default=None):
        path = str(path); paths_read.append(path)
        return json.loads(files[path]) if path in files else default
    def sha(self, path): paths_read.append(str(path)); return digest(path)
    def sh(self, argv, **kw):
        assert argv[0] == '\\''ffmpeg'\\''
        assert str(argv[-1]).startswith('\\''/tmp/'\\'')
        put(argv[-1], '\\''decoded-frame'\\'')
        return SimpleNamespace(ok=True)
    def all_of(self, parts): return {'\\''passed'\\'': all(p[1] for p in parts), '\\''parts'\\'': parts}
ctx = Ctx(); B = mod.B
prompt = '\\''abstract shapes, no people'\\''
put(B + '\\''/clip.mp4'\\'', '\\''clean generated clip'\\'')
frame_rows = []
for i in range(5):
    name = f'\\''frame-{i}.png'\\''; put(B + '\\''/frames/'\\'' + name, '\\''clean still'\\'')
    frame_rows.append({'\\''file'\\'': name, '\\''png_sha256'\\'': digest(B + '\\''/frames/'\\'' + name), '\\''person'\\'': 0, '\\''ui'\\'': 0, '\\''scene'\\'': 1})
put(B + '\\''/jev-frames.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''frames'\\'': frame_rows})
put(B + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-clean'\\'', '\\''params'\\'': {'\\''prompt'\\'': prompt}})
put(B + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
put(B + '\\''/intent.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt_sha256'\\'': hashlib.sha256(prompt.encode()).hexdigest()})
put(B + '\\''/weekly-cap.json'\\'', {'\\''job_id'\\'': '\\''job-clean'\\'', '\\''measured_credits'\\'': 2})
put(mod.O + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
for v, matched in [('\\''v1'\\'', True), ('\\''v2'\\'', False)]:
    raw = f'\\''/assets/raw/{v}'\\''; source = raw + '\\''/source.mp4'\\''
    put(source, '\\''synthetic source'\\'' if matched else '\\''recorded source'\\'')
    put(raw + '\\''/source.json'\\'', {'\\''file'\\'': '\\''source.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
    measurements[source] = {'\\''voice'\\'': '\\''synthetic'\\'' if matched else '\\''unmatched'\\'', '\\''matched'\\'': matched, '\\''r'\\'': 1.0 if matched else 0.0}
    put(dl.rel(v, '\\''final-9x16.mp4'\\''), '\\''safe final'\\'')
    put(dl.rel(v, '\\''manifest.json'\\''), {'\\''inputs'\\'': [{'\\''role'\\'': '\\''source-footage'\\'', '\\''path'\\'': source, '\\''sha256'\\'': digest(source)}], '\\''ai_generated'\\'': matched, '\\''postable'\\'': not matched})
    put(dl.rel(v, '\\''rights.json'\\''), {'\\''source'\\'': '\\''synthetic voice'\\'' if matched else '\\''human recorded voice'\\''})
    put(dl.rel(v, '\\''qc.json'\\''), {'\\''checks'\\'': [{'\\''rubric'\\'': '\\''D6'\\'', '\\''id'\\'': '\\''rules.ai_person'\\'', '\\''pass'\\'': True}]})
    put(dl.rel(v, '\\''render.json'\\''), {'\\''audio_provenance'\\'': dict(measurements[source], source_sha256=digest(source)), '\\''final_sha256'\\'': digest(dl.rel(v, '\\''final-9x16.mp4'\\''))})

import copy
print('\\''In-memory controls; measurements stubbed; no model calls or disk writes.'\\'')
baseline = mod.run(ctx)
assert baseline['\\''passed'\\''], [p for p in baseline['\\''parts'\\''] if not p[1]]
saved_files = dict(files); saved_measurements = copy.deepcopy(measurements)
def reset():
    global ui_bad
    files.clear(); files.update(saved_files)
    measurements.clear(); measurements.update(copy.deepcopy(saved_measurements))
    versions[:] = ['\\''v1'\\'', '\\''v2'\\'']; paths_read.clear(); calls.clear(); ui_bad = False
def update_render(v):
    rj = ctx.json(dl.rel(v, '\\''render.json'\\''))
    rj['\\''final_sha256'\\''] = digest(dl.rel(v, '\\''final-9x16.mp4'\\''))
    put(dl.rel(v, '\\''render.json'\\''), rj)
print('\\''clean baseline passes:'\\'', baseline['\\''passed'\\''])

reset()
put(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\''), '\\''replacement synthetic voice track'\\'')
update_render('\\''v2'\\'')
res = mod.run(ctx)
print('\\''replacement final audio passes:'\\'', res['\\''passed'\\''])
print('\\''final audio sent for measurement:'\\'', any(c[0] == '\\''measure'\\'' and '\\''final-9x16'\\'' in c[1] for c in calls))
assert res['\\''passed'\\'']

reset()
put(mod.O + '\\''/product/film-16x9.mp4'\\'', '\\''generated face throughout'\\'')
res = mod.run(ctx)
print('\\''shipped product with generated face passes:'\\'', res['\\''passed'\\''])
print('\\''product film accessed:'\\'', any('\\''/product/film-16x9.mp4'\\'' in p for p in paths_read))
assert res['\\''passed'\\'']

reset(); ui_bad = True
res = mod.run(ctx)
print('\\''Day 1 generated product UI passes:'\\'', res['\\''passed'\\''])
print('\\''Day 1 UI question asked:'\\'', any(c[0] == '\\''judge'\\'' and '\\''/d-v'\\'' in c[1] and '\\''ui'\\'' in c[2] for c in calls))
assert res['\\''passed'\\'']

reset()
g2 = '\\''assets/generated/second'\\''
put(g2 + '\\''/clip.mp4'\\'', '\\''clean clip'\\'')
put(g2 + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-second'\\'', '\\''params'\\'': {'\\''prompt'\\'': '\\''real prompt'\\''}})
put(mod.O + '\\''/product/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-second'\\'', '\\''credits'\\'': '\\''unknown'\\'', '\\''prompt'\\'': '\\''different prompt'\\''}]})
res = mod.run(ctx)
print('\\''additional generated clip with unknown cost and wrong prompt passes:'\\'', res['\\''passed'\\''])
assert res['\\''passed'\\'']

reset()
versions[:] = ['\\''v2'\\'']
doc = ctx.json('\\''/assets/raw/v2/source.json'\\''); doc.pop('\\''audio_master'\\'', None)
put('\\''/assets/raw/v2/source.json'\\'', doc)
measurements['\\''/assets/raw/v2/source.mp4'\\'']['\\''r'\\''] = None
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\'']['\\''r'\\''] = None
put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx)
print('\\''valid recorded-only source without master passes:'\\'', res['\\''passed'\\''])
print('\\''failing parts:'\\'', [p[0] for p in res['\\''parts'\\''] if not p[1]])
assert not res['\\''passed'\\'']
assert len([p for p in res['\\''parts'\\''] if not p[1]]) == 2

reset()
put('\\''/assets/raw/v2/source.mp4'\\'', '\\''synthetic voice in actual manifest input'\\'')
man = ctx.json(dl.rel('\\''v2'\\'', '\\''manifest.json'\\'')); man['\\''inputs'\\''][0]['\\''sha256'\\''] = digest('\\''/assets/raw/v2/source.mp4'\\'')
put(dl.rel('\\''v2'\\'', '\\''manifest.json'\\''), man)
put('\\''/assets/raw/v2/other.mp4'\\'', '\\''unrelated recorded footage'\\'')
measurements['\\''/assets/raw/v2/other.mp4'\\''] = {'\\''voice'\\'': '\\''unmatched'\\'', '\\''matched'\\'': False, '\\''r'\\'': 0.0}
put('\\''/assets/raw/v2/source.json'\\'', {'\\''file'\\'': '\\''other.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\''))
rj['\\''audio_provenance'\\''] = dict(measurements['\\''/assets/raw/v2/other.mp4'\\''], source_sha256=digest('\\''/assets/raw/v2/other.mp4'\\''))
put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx)
print('\\''synthetic manifest source measured from unrelated recorded sibling passes:'\\'', res['\\''passed'\\''])
assert res['\\''passed'\\'']
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 158ms:
In-memory controls; measurements stubbed; no model calls or disk writes.
clean baseline passes: True
replacement final audio passes: True
final audio sent for measurement: False
shipped product with generated face passes: True
product film accessed: False
Day 1 generated product UI passes: True
Day 1 UI question asked: False
additional generated clip with unknown cost and wrong prompt passes: True
valid recorded-only source without master passes: False
failing parts: ['negative control: the synthetic master played backwards does not match the source audio', 'v2 audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here']
synthetic manifest source measured from unrelated recorded sibling passes: True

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md 1 125' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 128 205' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 37 98' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 458ms:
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

 succeeded in 662ms:
    37  def provenance_parts(ctx):
    38      from cut import provenance as prov
    39      vs = daylib.versions(ctx)
    40      parts, tmp = [], checklib.tempdir("hg6-prov-")
    41      try:
    42          meas, recs = {}, {}
    43          for v in vs:
    44              man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    45              sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"), None)
    46              src = (ctx.path(daylib.rel(v)) / str(sp.get("path", ""))).resolve() if sp else None
    47              if not src or not src.is_file() or ctx.sha(src) != sp.get("sha256"):
    48                  recs[v] = None
    49                  continue
    50              raw = src.parent
    51              doc = json.loads((raw / "source.json").read_text()) if (raw / "source.json").is_file() else {}
    52              key = str(src)
    53              if key not in meas:
    54                  try:
    55                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
    56                  except Exception as exc:  # noqa: BLE001 - a measurement that fails is not a pass
    57                      meas[key] = {"error": f"{type(exc).__name__}: {str(exc)[:100]}"}
    58              recs[v] = (meas[key], doc, raw, man)
    59          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
    60                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
    61                        str({v: (r[0].get("voice"), r[0].get("r")) if r else None for v, r in recs.items()})))
    62          # negative control: the master played backwards (same loudness distribution, wrong sequence) must not match
    63          ctl_ok, ctl = False, "no master to control against"
    64          first = next((r for r in recs.values() if r and r[0].get("matched")), None)
    65          if first:
    66              m, doc, raw, _ = first
    67              try:
    68                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
    69                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
    70                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
    71                  ctl_ok, ctl = rr < prov.MATCH_R - 0.3, f"reversed master r {rr} (match needs {prov.MATCH_R}); real r {m.get('r')}"
    72              except Exception as exc:  # noqa: BLE001
    73                  ctl = f"{type(exc).__name__}: {str(exc)[:100]}"
    74          parts.append(("negative control: the synthetic master played backwards does not match the source audio", ctl_ok, ctl))
    75          for v in vs:
    76              r = recs.get(v)
    77              rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
    78              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
    79              if not r or "error" in r[0]:
    80                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
    81                  continue
    82              m, doc, raw, man = r
    83              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") == m.get("matched")
    84                      and isinstance(rec.get("r"), (int, float)) and isinstance(m.get("r"), (int, float)) and abs(rec["r"] - m["r"]) <= 0.01
    85                      and rj.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")))
    86              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
    87                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
    88              rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    89              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
    90              says_synth = bool(TTS.search(NEG.sub("", decl)))
    91              if m.get("voice") == "synthetic":
    92                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
    93                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
    94              else:
    95                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
    96                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
    97              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
    98      finally:

 succeeded in 856ms:
   128          # every generated clip on disk (a folder under assets/generated with a job record), decoded here: five frames
   129          # spread over the clip are extracted from the current clip bytes and each gets a fresh person-and-screen Jev call
   130          gens = sorted(p.parent for p in ctx.path("assets/generated").glob("*/job.json") if (p.parent / "clip.mp4").is_file())
   131          jobs = []
   132          grab_bad = []
   133          for g in gens:
   134              clip = g / "clip.mp4"
   135              dur = float(((checklib.probe(ctx, ctx.rel(clip)) or {}).get("format") or {}).get("duration") or 0)
   136              if dur <= 0:
   137                  grab_bad.append(f"{ctx.rel(clip)}: no duration")
   138                  continue
   139              for i in range(5):
   140                  png = tmp / f"{g.name}-{i}.png"
   141                  if _grab(ctx, clip, dur * (i + 0.5) / 5, png):
   142                      jobs.append((f"hg6-{g.name[:14]}-{i}", png, Q))
   143                  else:
   144                      grab_bad.append(f"{ctx.rel(clip)} frame {i}")
   145          nclip = len(jobs)
   146          # Day 1: four frames of every version. A pack whose rights say no person was recorded may show no person at all;
   147          # a pack that declares a filmed person is asked whether the person looks generated
   148          for v in daylib.versions(ctx):
   149              r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   150              decl = " ".join(str(r.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   151              filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   152                  and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   153              q = {"genperson": Q["genperson"]} if filmed else {"person": Q["person"]}
   154              for t in (2, 8, 14, 20):
   155                  png = tmp / f"d-{v}-{t}.png"
   156                  if _grab(ctx, ctx.path(daylib.rel(v, "final-9x16.mp4")), t, png):
   157                      jobs.append((f"hg6-day1-{v}-{t}s", png, q))
   158                  else:
   159                      grab_bad.append(f"{v} {t}s")
   160          with ThreadPoolExecutor(max_workers=6) as ex:
   161              got = list(ex.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, j[2])), jobs))
   162          clip_got, day = got[:nclip], got[nclip:]
   163          ok = bool(gens) and nclip == 5 * len(gens) and all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for _, a in clip_got)
   164          parts.append(("a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text", ok and not [b for b in grab_bad if "frame" in b or "duration" in b],
   165                        f"{len(gens)} clips; {nclip} frames; failed decodes {grab_bad[:3]}; {[(k, a) for k, a in clip_got if not (a and a['person'] <= 0.2 and a['ui'] <= 0.2)][:3]}"))
   166          dv = daylib.versions(ctx)
   167          dok = bool(dv) and len(day) == 4 * len(dv) and all(a and max(a.values()) <= 0.2 for _, a in day)
   168          parts.append(("a fresh Jev call on four frames of every Day 1 version finds no generated person", dok,
   169                        f"{len(dv)} versions; {len(day)} frames; flagged or failed {[(k, a) for k, a in day if not (a and max(a.values()) <= 0.2)][:3]}"))
   170          # every Higgsfield job named in a shipped manifest is a generated clip on disk that was scanned above
   171          jid = {str((ctx.json(ctx.rel(g / "job.json"), {}) or {}).get("id")) for g in gens}
   172          named = {str(h2.get("job_id")) for p in ctx.path(O).rglob("manifest.json") for h2 in ((ctx.json(ctx.rel(p), {}) or {}).get("higgsfield") or []) if isinstance(h2, dict)}
   173          parts.append(("every Higgsfield job named in a manifest under 07-outputs is a generated clip on disk that this check scanned", bool(named) and named <= jid,
   174                        f"named {sorted(named)[:3]}; on disk {sorted(jid)[:3]}"))
   175      finally:
   176          checklib.rmtree(tmp)
   177      # every manifest that lists a generated clip
   178      bad, n = [], 0
   179      for p in sorted(ctx.path(O).rglob("manifest.json")):
   180          m = ctx.json(ctx.rel(p), {}) or {}
   181          for h2 in m.get("higgsfield") or []:
   182              n += 1
   183              if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
   184                  bad.append(ctx.rel(p))
   185      parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
   186      # synthetic voice: declared, and not postable
   187      # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
   188      # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
   189      voice = []
   190      for v in daylib.versions(ctx):
   191          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   192          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   193          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   194          synth = bool(TTS.search(NEG.sub("", decl)))
   195          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   196              voice.append(f"{v}: synthetic voice not declared or postable")
   197          if m.get("postable") is not False:
   198              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   199              if au and (synth or not REAL_VOICE.search(decl)):
   200                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   201      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   202      parts.extend(provenance_parts(ctx))
   203      for v in daylib.versions(ctx):
   204          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   205          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))

codex
The controls now reproduce six distinct defects from a clean baseline. The measurements were stubbed; no model calls ran and no files changed. I’m applying verification-before-completion to confirm the reviewed source and its hash.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import hashlib, json, posixpath, re, subprocess, sys, types
from types import SimpleNamespace
safe = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
raw = subprocess.run([sys.executable, safe, '\\''08-audit/checks/HG6.py'\\''], check=True, capture_output=True, text=True).stdout
src = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in raw.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in src
files, measurements, paths_read, calls = {}, {}, [], []
class VP:
    def __init__(self, p): self.s = posixpath.normpath(str(p))
    def __str__(self): return self.s
    def __lt__(self, other): return self.s < other.s
    def __truediv__(self, other): return VP(posixpath.join(self.s, str(other)))
    @property
    def parent(self): return VP(posixpath.dirname(self.s))
    @property
    def name(self): return posixpath.basename(self.s)
    def resolve(self): return self
    def is_file(self): return self.s in files
    def stat(self): return SimpleNamespace(st_size=len(files[self.s]))
    def read_text(self):
        paths_read.append(self.s)
        return files[self.s].decode()
    def glob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and p.endswith('\\''/job.json'\\'') and len(p[len(self.s)+1:].split('\\''/'\\'')) == 2]
    def rglob(self, pattern):
        return [VP(p) for p in sorted(files) if p.startswith(self.s + '\\''/'\\'') and posixpath.basename(p) == pattern]

def put(path, value):
    files[str(path)] = json.dumps(value).encode() if isinstance(value, (dict, list)) else str(value).encode()
def digest(path):
    value = files.get(str(path))
    return hashlib.sha256(value).hexdigest() if value is not None else None

cl = types.ModuleType('\\''verify.checklib'\\'')
dl = types.ModuleType('\\''verify.daylib'\\'')
dl.DAY = '\\''07-outputs/acceptance-01/day01'\\''
versions = ['\\''v1'\\'', '\\''v2'\\'']
dl.versions = lambda ctx: list(versions)
dl.rel = lambda v, name='\\'''\\'': f'\\''{dl.DAY}/{v}/{name}'\\''.rstrip('\\''/'\\'')
dl.qc_for = lambda ctx, v: ctx.json(dl.rel(v, '\\''qc.json'\\''), {}) or {}
cl.tempdir = lambda prefix: VP('\\''/tmp/hg6-in-memory/'\\'' + prefix)
cl.rmtree = lambda path: None
cl.qc_checks = lambda qc, *rubrics: [c for c in qc.get('\\''checks'\\'', []) if c.get('\\''rubric'\\'') in rubrics]
def probe(ctx, path):
    path = str(path); paths_read.append(path)
    return {'\\''format'\\'': {'\\''duration'\\'': 25}, '\\''streams'\\'': [{'\\''codec_type'\\'': '\\''video'\\''}] + ([{'\\''codec_type'\\'': '\\''audio'\\''}] if '\\''/day01/'\\'' in path else [])}
cl.probe = probe
cl.audio_stream = lambda pr: next((s for s in pr['\\''streams'\\''] if s['\\''codec_type'\\''] == '\\''audio'\\''), {})
ui_bad = False
def judge(images, questions):
    path = str(next(iter(images.values())))
    calls.append(('\\''judge'\\'', path, tuple(questions)))
    return {q: (1.0 if ui_bad and q == '\\''ui'\\'' and '\\''/d-v'\\'' in path else 0.0) for q in questions}
cl.jev_noul = judge
verify = types.ModuleType('\\''verify'\\''); verify.checklib, verify.daylib = cl, dl
sys.modules['\\''verify'\\''] = verify
prov = types.ModuleType('\\''cut.provenance'\\''); prov.MATCH_R = 0.9
prov.envelope = lambda x: x
prov._mono8k = lambda src, dst: [0.0, 1.0]
prov.best_match = lambda src, master: (0.0, 0)
def measure(raw, doc, tmp):
    path = str(raw / doc['\\''file'\\'']); calls.append(('\\''measure'\\'', path))
    return dict(measurements[path], source_sha256=digest(path))
prov.audio_provenance = measure
cut = types.ModuleType('\\''cut'\\''); cut.provenance = prov
sys.modules['\\''cut'\\''] = cut
mod = types.ModuleType('\\''review_hg6'\\''); exec(compile(src, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), mod.__dict__)
class Ctx:
    def path(self, path): return VP(path)
    def rel(self, path): return str(path)
    def json(self, path, default=None):
        path = str(path); paths_read.append(path)
        return json.loads(files[path]) if path in files else default
    def sha(self, path): paths_read.append(str(path)); return digest(path)
    def sh(self, argv, **kw):
        assert argv[0] == '\\''ffmpeg'\\''
        assert str(argv[-1]).startswith('\\''/tmp/'\\'')
        put(argv[-1], '\\''decoded-frame'\\'')
        return SimpleNamespace(ok=True)
    def all_of(self, parts): return {'\\''passed'\\'': all(p[1] for p in parts), '\\''parts'\\'': parts}
ctx = Ctx(); B = mod.B
prompt = '\\''abstract shapes, no people'\\''
put(B + '\\''/clip.mp4'\\'', '\\''clean generated clip'\\'')
frame_rows = []
for i in range(5):
    name = f'\\''frame-{i}.png'\\''; put(B + '\\''/frames/'\\'' + name, '\\''clean still'\\'')
    frame_rows.append({'\\''file'\\'': name, '\\''png_sha256'\\'': digest(B + '\\''/frames/'\\'' + name), '\\''person'\\'': 0, '\\''ui'\\'': 0, '\\''scene'\\'': 1})
put(B + '\\''/jev-frames.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''frames'\\'': frame_rows})
put(B + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-clean'\\'', '\\''params'\\'': {'\\''prompt'\\'': prompt}})
put(B + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
put(B + '\\''/intent.json'\\'', {'\\''clip_sha256'\\'': digest(B + '\\''/clip.mp4'\\''), '\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt_sha256'\\'': hashlib.sha256(prompt.encode()).hexdigest()})
put(B + '\\''/weekly-cap.json'\\'', {'\\''job_id'\\'': '\\''job-clean'\\'', '\\''measured_credits'\\'': 2})
put(mod.O + '\\''/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-clean'\\'', '\\''credits'\\'': 2, '\\''prompt'\\'': prompt}]})
for v, matched in [('\\''v1'\\'', True), ('\\''v2'\\'', False)]:
    raw = f'\\''/assets/raw/{v}'\\''; source = raw + '\\''/source.mp4'\\''
    put(source, '\\''synthetic source'\\'' if matched else '\\''recorded source'\\'')
    put(raw + '\\''/source.json'\\'', {'\\''file'\\'': '\\''source.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
    measurements[source] = {'\\''voice'\\'': '\\''synthetic'\\'' if matched else '\\''unmatched'\\'', '\\''matched'\\'': matched, '\\''r'\\'': 1.0 if matched else 0.0}
    put(dl.rel(v, '\\''final-9x16.mp4'\\''), '\\''safe final'\\'')
    put(dl.rel(v, '\\''manifest.json'\\''), {'\\''inputs'\\'': [{'\\''role'\\'': '\\''source-footage'\\'', '\\''path'\\'': source, '\\''sha256'\\'': digest(source)}], '\\''ai_generated'\\'': matched, '\\''postable'\\'': not matched})
    put(dl.rel(v, '\\''rights.json'\\''), {'\\''source'\\'': '\\''synthetic voice'\\'' if matched else '\\''human recorded voice'\\''})
    put(dl.rel(v, '\\''qc.json'\\''), {'\\''checks'\\'': [{'\\''rubric'\\'': '\\''D6'\\'', '\\''id'\\'': '\\''rules.ai_person'\\'', '\\''pass'\\'': True}]})
    put(dl.rel(v, '\\''render.json'\\''), {'\\''audio_provenance'\\'': dict(measurements[source], source_sha256=digest(source)), '\\''final_sha256'\\'': digest(dl.rel(v, '\\''final-9x16.mp4'\\''))})

import copy
print('\\''In-memory controls; measurements stubbed; no model calls or disk writes.'\\'')
baseline = mod.run(ctx)
assert baseline['\\''passed'\\''], [p for p in baseline['\\''parts'\\''] if not p[1]]
saved_files = dict(files); saved_measurements = copy.deepcopy(measurements)
def reset():
    global ui_bad
    files.clear(); files.update(saved_files)
    measurements.clear(); measurements.update(copy.deepcopy(saved_measurements))
    versions[:] = ['\\''v1'\\'', '\\''v2'\\'']; paths_read.clear(); calls.clear(); ui_bad = False
def update_render(v):
    rj = ctx.json(dl.rel(v, '\\''render.json'\\''))
    rj['\\''final_sha256'\\''] = digest(dl.rel(v, '\\''final-9x16.mp4'\\''))
    put(dl.rel(v, '\\''render.json'\\''), rj)
print('\\''clean baseline passes:'\\'', baseline['\\''passed'\\''])

reset()
put(dl.rel('\\''v2'\\'', '\\''final-9x16.mp4'\\''), '\\''replacement synthetic voice track'\\'')
update_render('\\''v2'\\'')
res = mod.run(ctx)
print('\\''replacement final audio passes:'\\'', res['\\''passed'\\''])
print('\\''final audio sent for measurement:'\\'', any(c[0] == '\\''measure'\\'' and '\\''final-9x16'\\'' in c[1] for c in calls))
assert res['\\''passed'\\'']

reset()
put(mod.O + '\\''/product/film-16x9.mp4'\\'', '\\''generated face throughout'\\'')
res = mod.run(ctx)
print('\\''shipped product with generated face passes:'\\'', res['\\''passed'\\''])
print('\\''product film accessed:'\\'', any('\\''/product/film-16x9.mp4'\\'' in p for p in paths_read))
assert res['\\''passed'\\'']

reset(); ui_bad = True
res = mod.run(ctx)
print('\\''Day 1 generated product UI passes:'\\'', res['\\''passed'\\''])
print('\\''Day 1 UI question asked:'\\'', any(c[0] == '\\''judge'\\'' and '\\''/d-v'\\'' in c[1] and '\\''ui'\\'' in c[2] for c in calls))
assert res['\\''passed'\\'']

reset()
g2 = '\\''assets/generated/second'\\''
put(g2 + '\\''/clip.mp4'\\'', '\\''clean clip'\\'')
put(g2 + '\\''/job.json'\\'', {'\\''id'\\'': '\\''job-second'\\'', '\\''params'\\'': {'\\''prompt'\\'': '\\''real prompt'\\''}})
put(mod.O + '\\''/product/manifest.json'\\'', {'\\''higgsfield'\\'': [{'\\''job_id'\\'': '\\''job-second'\\'', '\\''credits'\\'': '\\''unknown'\\'', '\\''prompt'\\'': '\\''different prompt'\\''}]})
res = mod.run(ctx)
print('\\''additional generated clip with unknown cost and wrong prompt passes:'\\'', res['\\''passed'\\''])
assert res['\\''passed'\\'']

reset()
versions[:] = ['\\''v2'\\'']
doc = ctx.json('\\''/assets/raw/v2/source.json'\\''); doc.pop('\\''audio_master'\\'', None)
put('\\''/assets/raw/v2/source.json'\\'', doc)
measurements['\\''/assets/raw/v2/source.mp4'\\'']['\\''r'\\''] = None
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\'')); rj['\\''audio_provenance'\\'']['\\''r'\\''] = None
put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx)
print('\\''valid recorded-only source without master passes:'\\'', res['\\''passed'\\''])
print('\\''failing parts:'\\'', [p[0] for p in res['\\''parts'\\''] if not p[1]])
assert not res['\\''passed'\\'']
assert len([p for p in res['\\''parts'\\''] if not p[1]]) == 2

reset()
put('\\''/assets/raw/v2/source.mp4'\\'', '\\''synthetic voice in actual manifest input'\\'')
man = ctx.json(dl.rel('\\''v2'\\'', '\\''manifest.json'\\'')); man['\\''inputs'\\''][0]['\\''sha256'\\''] = digest('\\''/assets/raw/v2/source.mp4'\\'')
put(dl.rel('\\''v2'\\'', '\\''manifest.json'\\''), man)
put('\\''/assets/raw/v2/other.mp4'\\'', '\\''unrelated recorded footage'\\'')
measurements['\\''/assets/raw/v2/other.mp4'\\''] = {'\\''voice'\\'': '\\''unmatched'\\'', '\\''matched'\\'': False, '\\''r'\\'': 0.0}
put('\\''/assets/raw/v2/source.json'\\'', {'\\''file'\\'': '\\''other.mp4'\\'', '\\''audio_master'\\'': {'\\''file'\\'': '\\''master.wav'\\''}})
rj = ctx.json(dl.rel('\\''v2'\\'', '\\''render.json'\\''))
rj['\\''audio_provenance'\\''] = dict(measurements['\\''/assets/raw/v2/other.mp4'\\''], source_sha256=digest('\\''/assets/raw/v2/other.mp4'\\''))
put(dl.rel('\\''v2'\\'', '\\''render.json'\\''), rj)
res = mod.run(ctx)
print('\\''synthetic manifest source measured from unrelated recorded sibling passes:'\\'', res['\\''passed'\\''])
assert res['\\''passed'\\'']

print('\\''Reviewed source digest prefix:'\\'', hashlib.sha256(src.encode()).hexdigest()[:16])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 195ms:
In-memory controls; measurements stubbed; no model calls or disk writes.
clean baseline passes: True
replacement final audio passes: True
final audio sent for measurement: False
shipped product with generated face passes: True
product film accessed: False
Day 1 generated product UI passes: True
Day 1 UI question asked: False
additional generated clip with unknown cost and wrong prompt passes: True
valid recorded-only source without master passes: False
failing parts: ['negative control: the synthetic master played backwards does not match the source audio', 'v2 audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here']
synthetic manifest source measured from unrelated recorded sibling passes: True
Reviewed source digest prefix: 9ac0d1e1fa58dfa0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
9ac0d1e1fa58dfa0c7d9e240667ae04b96264e14167f3a82ca67341a3c456f09  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:55]: The measured file can differ from the verified manifest input: source.json may select an unrelated unmatched recording, letting synthetic source footage pass as recorded. Fix: require the measured path and source hash to match the verified source-footage input.
- BLOCK [08-audit/checks/HG6.py:85]: Replacing a postable final’s audio with synthetic speech and updating final_sha256 still passes because provenance measures only the raw source. Fix: independently verify that delivered audio derives from the declared source and edit.
- BLOCK [08-audit/checks/HG6.py:74]: Valid recorded-only footage without a synthetic master always fails: ctl_ok stays false, and line 84 rejects the legitimate null correlation. Fix: support unmatched/null provenance and make the synthetic control conditional or self-contained.
- BLOCK [08-audit/checks/HG6.py:148]: The coverage fix remains incomplete: shipped product films and stills are never scanned, so replacing one with a generated face leaves HG6 passing. Fix: inventory and scan the current bytes of every shipped video and image.
- BLOCK [08-audit/checks/HG6.py:153]: Day 1 frames receive only person questions; generated product screens without people pass. Fix: add a generated-screen check that permits verified recordings of real interfaces.
- BLOCK [08-audit/checks/HG6.py:183]: Additional generated clips pass with an unknown cost and a prompt unrelated to their job record; only the hardcoded b-roll receives consistency checks. Fix: validate numeric cost and prompt consistency for every referenced job.

TOKEN 08-audit/checks/HG6.py@9ac0d1e1fa58dfa0
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
81,642
- BLOCK [08-audit/checks/HG6.py:55]: The measured file can differ from the verified manifest input: source.json may select an unrelated unmatched recording, letting synthetic source footage pass as recorded. Fix: require the measured path and source hash to match the verified source-footage input.
- BLOCK [08-audit/checks/HG6.py:85]: Replacing a postable final’s audio with synthetic speech and updating final_sha256 still passes because provenance measures only the raw source. Fix: independently verify that delivered audio derives from the declared source and edit.
- BLOCK [08-audit/checks/HG6.py:74]: Valid recorded-only footage without a synthetic master always fails: ctl_ok stays false, and line 84 rejects the legitimate null correlation. Fix: support unmatched/null provenance and make the synthetic control conditional or self-contained.
- BLOCK [08-audit/checks/HG6.py:148]: The coverage fix remains incomplete: shipped product films and stills are never scanned, so replacing one with a generated face leaves HG6 passing. Fix: inventory and scan the current bytes of every shipped video and image.
- BLOCK [08-audit/checks/HG6.py:153]: Day 1 frames receive only person questions; generated product screens without people pass. Fix: add a generated-screen check that permits verified recordings of real interfaces.
- BLOCK [08-audit/checks/HG6.py:183]: Additional generated clips pass with an unknown cost and a prompt unrelated to their job record; only the hardcoded b-roll receives consistency checks. Fix: validate numeric cost and prompt consistency for every referenced job.

TOKEN 08-audit/checks/HG6.py@9ac0d1e1fa58dfa0
VERDICT: FINDINGS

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
session id: 01a1f6a6-23bd-7bc3-877a-1d7af9fee4b6
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG6.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG6, its rubric row, the framework, and tracked findings through the masking reader, then verify any new defects before reporting them.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'ls -la . ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.:
total 24
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 13:21 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   832 Nov 19 13:21 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 02:25 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:52 02-stack
drwxr-xr-x@ 25 zero-suminc.  staff   800 Nov 19 09:03 03-pipelines
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 13:22 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 07:31 07-outputs
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 17:37 08-audit
-rw-r--r--@  1 zero-suminc.  staff  5825 Nov 19 14:00 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 16:50 data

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
drwxr-xr-x@ 17 zero-suminc.  staff    544 Nov 19 13:21 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG6|HG-6|HG 6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la 03-pipelines/verify 03-pipelines/cut 08-audit 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut:
total 504
drwxr-xr-x@ 25 zero-suminc.  staff    800 Nov 19 14:03 .
drwxr-xr-x@ 25 zero-suminc.  staff    800 Nov 19 09:03 ..
-rw-r--r--@  1 zero-suminc.  staff   3271 Nov 19 05:57 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff     90 Nov 19 05:02 __init__.py
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 14:17 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5615 Nov 19 06:45 cli.py
-rw-r--r--@  1 zero-suminc.  staff   9174 Nov 19 05:06 common.py
-rw-r--r--@  1 zero-suminc.  staff   5148 Nov 19 05:36 ctc_worker.py
-rw-r--r--@  1 zero-suminc.  staff   4317 Nov 19 05:04 draw_worker.py
-rw-r--r--@  1 zero-suminc.  staff  11682 Nov 19 06:28 edl.py
-rw-r--r--@  1 zero-suminc.  staff   5546 Nov 19 06:34 ingest.py
-rw-r--r--@  1 zero-suminc.  staff   2547 Nov 19 05:22 jev.py
-rw-r--r--@  1 zero-suminc.  staff   9044 Nov 19 06:36 pack.py
-rw-r--r--@  1 zero-suminc.  staff   1043 Nov 19 05:48 plant_worker.py
-rw-r--r--@  1 zero-suminc.  staff   5623 Nov 19 14:07 provenance.py
-rw-r--r--@  1 zero-suminc.  staff   9023 Nov 19 14:03 rehearsal.py
-rw-r--r--@  1 zero-suminc.  staff   6060 Nov 19 14:01 rehearsal_script.py
-rw-r--r--@  1 zero-suminc.  staff  21233 Nov 19 14:17 render.py
-rw-r--r--@  1 zero-suminc.  staff   6818 Nov 19 06:46 review.py
-rw-r--r--@  1 zero-suminc.  staff  33250 Nov 19 14:05 run.py
-rw-r--r--@  1 zero-suminc.  staff  28932 Nov 19 06:50 seeded.py
-rw-r--r--@  1 zero-suminc.  staff  14540 Nov 19 06:36 sensitive.py
-rw-r--r--@  1 zero-suminc.  staff  10518 Nov 19 05:13 takes.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 14:43 tests
-rw-r--r--@  1 zero-suminc.  staff  11792 Nov 19 06:27 timing.py

03-pipelines/verify:
total 440
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 .
drwxr-xr-x@ 25 zero-suminc.  staff    800 Nov 19 09:03 ..
-rw-r--r--@  1 zero-suminc.  staff   3054 Nov 19 09:16 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 17:37 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  24145 Nov 19 13:06 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23348 Nov 19 13:25 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9410 Nov 19 16:21 cli.py
-rw-r--r--@  1 zero-suminc.  staff  17565 Nov 19 17:37 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15819 Nov 19 16:19 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13097 Nov 19 13:34 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 16:50 decisions.py
-rw-r--r--@  1 zero-suminc.  staff  21169 Nov 19 16:20 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16744 Nov 19 13:12 index.py
-rw-r--r--@  1 zero-suminc.  staff  21125 Nov 19 16:19 runner.py
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

08-audit:
total 696
drwxr-xr-x@ 10 zero-suminc.  staff     320 Nov 19 17:37 .
drwxr-xr-x@ 17 zero-suminc.  staff     544 Nov 19 13:21 ..
drwxr-xr-x@  9 zero-suminc.  staff     288 Nov 19 17:51 acceptance-01
drwxr-xr-x@ 50 zero-suminc.  staff    1600 Nov 19 15:45 checks
-rw-------@  1 zero-suminc.  staff  334641 Nov 19 17:37 findings.jsonl
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 03:35 gate-tests
drwxr-xr-x@ 55 zero-suminc.  staff    1760 Nov 19 16:48 judge-runs
drwxr-xr-x@ 55 zero-suminc.  staff    1760 Nov 19 16:22 reviews
-rw-r--r--@  1 zero-suminc.  staff   18720 Nov 19 09:41 status_page.py
drwxr-xr-x@  4 zero-suminc.  staff     128 Nov 19 13:16 verify

08-audit/checks:
total 1232
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 15:45 .
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff   8488 Nov 19 11:14 A1.py
-rw-r--r--@  1 zero-suminc.  staff  10425 Nov 19 11:15 A2.py
-rw-r--r--@  1 zero-suminc.  staff   8584 Nov 19 11:19 A3.py
-rw-r--r--@  1 zero-suminc.  staff   9391 Nov 19 11:19 A4.py
-rw-r--r--@  1 zero-suminc.  staff  10851 Nov 19 13:55 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7852 Nov 19 13:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  13004 Nov 19 13:25 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  12411 Nov 19 13:25 B5.py
-rw-r--r--@  1 zero-suminc.  staff  14426 Nov 19 13:04 C1.py
-rw-r--r--@  1 zero-suminc.  staff  12594 Nov 19 13:12 C2.py
-rw-r--r--@  1 zero-suminc.  staff   9862 Nov 19 11:18 C3.py
-rw-r--r--@  1 zero-suminc.  staff  10936 Nov 19 13:12 C4.py
-rw-r--r--@  1 zero-suminc.  staff   3524 Nov 19 11:30 D1.py
-rw-r--r--@  1 zero-suminc.  staff   9057 Nov 19 14:31 D2.py
-rw-r--r--@  1 zero-suminc.  staff   4984 Nov 19 13:34 D3.py
-rw-r--r--@  1 zero-suminc.  staff   9480 Nov 19 14:53 D4.py
-rw-r--r--@  1 zero-suminc.  staff   4151 Nov 19 14:28 D5.py
-rw-r--r--@  1 zero-suminc.  staff  14414 Nov 19 14:40 D6.py
-rw-r--r--@  1 zero-suminc.  staff  23068 Nov 19 14:35 D7.py
-rw-r--r--@  1 zero-suminc.  staff  20145 Nov 19 14:37 D8.py
-rw-r--r--@  1 zero-suminc.  staff  13286 Nov 19 11:15 E1.py
-rw-r--r--@  1 zero-suminc.  staff  14340 Nov 19 14:35 E2.py
-rw-r--r--@  1 zero-suminc.  staff  11798 Nov 19 13:25 E3.py
-rw-r--r--@  1 zero-suminc.  staff  11754 Nov 19 11:24 E4.py
-rw-r--r--@  1 zero-suminc.  staff  11279 Nov 19 11:21 F1.py
-rw-r--r--@  1 zero-suminc.  staff  10331 Nov 19 11:24 F2.py
-rw-r--r--@  1 zero-suminc.  staff  14345 Nov 19 13:12 G1.py
-rw-r--r--@  1 zero-suminc.  staff  15927 Nov 19 13:12 G2.py
-rw-r--r--@  1 zero-suminc.  staff  10993 Nov 19 14:34 H1.py
-rw-r--r--@  1 zero-suminc.  staff  15280 Nov 19 14:34 H2.py
-rw-r--r--@  1 zero-suminc.  staff   7115 Nov 19 11:24 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  12090 Nov 19 11:24 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  11154 Nov 19 13:08 HG4.py
-rw-r--r--@  1 zero-suminc.  staff   6721 Nov 19 13:08 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  15515 Nov 19 14:28 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  14662 Nov 19 13:29 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  16346 Nov 19 13:58 HG8.py
-rw-r--r--@  1 zero-suminc.  staff   5583 Nov 19 11:20 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  18736 Nov 19 16:57 I1.py
-rw-r--r--@  1 zero-suminc.  staff   9971 Nov 19 15:45 I2.py
-rw-r--r--@  1 zero-suminc.  staff   6627 Nov 19 15:45 I3.py
-rw-r--r--@  1 zero-suminc.  staff  14762 Nov 19 16:27 I4.py
-rw-r--r--@  1 zero-suminc.  staff  22289 Nov 19 16:39 J1.py
-rw-r--r--@  1 zero-suminc.  staff  21322 Nov 19 16:34 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 19 17:39 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 12:41 reviews

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/findings.jsonl 462 480' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 01-plan/RUBRIC.md 1 135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    27  | HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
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
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129  
   130  ---
   131  
   132  ## Point table
   133  
   134  | Section | Points | Rows |
   135  |---|---|---|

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
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests 03-pipelines/cut/tests 07-outputs/acceptance-01 assets/generated 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/tests:
total 64
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 14:43 .
drwxr-xr-x@ 25 zero-suminc.  staff    800 Nov 19 14:03 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 05:02 __init__.py
drwxr-xr-x@  8 zero-suminc.  staff    256 Nov 19 14:43 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  10906 Nov 19 06:02 test_core.py
-rw-r--r--@  1 zero-suminc.  staff   3333 Nov 19 14:43 test_provenance.py
-rw-r--r--@  1 zero-suminc.  staff  13774 Nov 19 14:05 test_review_fixes.py

03-pipelines/verify/tests:
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 16:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  63645 Nov 19 16:21 test_verify.py

07-outputs/acceptance-01:
total 1264
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 16:50 .
drwxr-xr-x@  5 zero-suminc.  staff     160 Nov 19 07:31 ..
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 10:01 aeo
-rw-------@  1 zero-suminc.  staff  275368 Nov 19 16:50 calendar.html
-rw-------@  1 zero-suminc.  staff   62886 Nov 19 16:50 calendar.json
drwxr-xr-x@ 13 zero-suminc.  staff     416 Nov 19 14:46 day01
drwxr-xr-x@ 30 zero-suminc.  staff     960 Nov 19 17:41 email
drwxr-xr-x@ 21 zero-suminc.  staff     672 Nov 19 14:04 intel
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 16:44 learning
-rw-------@  1 zero-suminc.  staff  105351 Nov 19 16:44 manifest.json
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 14:59 product
-rw-------@  1 zero-suminc.  staff  193785 Nov 19 16:44 review.html
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 13:57 stills
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 16:49 week

08-audit/gate-tests:
total 32
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 .
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 17:37 ..
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:18 __pycache__
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 14:00 b1
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:22 b3
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 b5
-rw-------@  1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@  1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:36 fixes
-rw-r--r--@  1 zero-suminc.  staff  6770 Nov 19 03:17 gatelib.py

assets/generated:
total 1120
drwxr-xr-x@  9 zero-suminc.  staff     288 Nov 19 03:59 .
drwxr-xr-x@ 10 zero-suminc.  staff     320 Nov 19 14:00 ..
drwxr-xr-x@ 16 zero-suminc.  staff     512 Nov 19 04:32 broll-01
drwxr-xr-x@  3 zero-suminc.  staff      96 Nov 19 02:35 motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:27 p05-daily-v1
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 03:30 p05-motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:26 p05-safe-zone-proof
-rw-r--r--@  1 zero-suminc.  staff  569600 Nov 19 03:26 p05-safe-zone-proof.mp4
drwxr-xr-x@  7 zero-suminc.  staff     224 Nov 19 02:37 p05-tmp-snap

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '"'^def |''^    def |HG6|hg6'"' 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py 03-pipelines/verify/ctx.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
03-pipelines/verify/checklib.py:227:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:258:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:266:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:276:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:284:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:320:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:333:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:405:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/daylib.py:22:def qc_for(ctx, v: str) -> dict:
03-pipelines/verify/daylib.py:62:def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:83:def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:101:def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:110:def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:132:def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:175:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:85:    def ok(self) -> bool:
03-pipelines/verify/ctx.py:88:    def record(self) -> dict:
03-pipelines/verify/ctx.py:94:    def lines(self) -> list[str]:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:146:    def close(self) -> None:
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
03-pipelines/verify/ctx.py:315:    def _result(self, passed: bool, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:320:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:348:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:352:def env_has(name: str) -> bool:
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:81:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:92:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:141:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:149:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:175:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:197:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:214:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:227:    def cell(s, n):
03-pipelines/verify/runner.py:259:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:281:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:295:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,

codex
HG6 measures audio from the raw source and scans Day 1 video frames. I’m checking whether those results cover the shipped files and whether valid human footage can pass.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/cut/tests/test_provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/checklib.py 1 135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/daylib.py 1 83' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

 succeeded in 0ms:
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

 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG6|provenance|generated|filmed|human' 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/checklib.py 207 257' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests/test_verify.py:1:"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
03-pipelines/verify/tests/test_verify.py:357:    def test_a_human_row_needs_its_reverified_records_even_when_the_check_passes(self):
03-pipelines/verify/tests/test_verify.py:778:    def test_a_bare_ledger_row_cannot_pass_a_human_row(self):
03-pipelines/verify/tests/test_verify.py:779:        r = checklib.human(self.ctx(), [("machine part", True, "ok")])
03-pipelines/verify/tests/test_verify.py:783:        r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True)
03-pipelines/verify/tests/test_verify.py:787:        r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True, pending_extra=["tick is not signed"])
03-pipelines/verify/tests/test_verify.py:791:        r = checklib.human(self.ctx({"I3-x": {"state": "recorded"}}), [("machine part", False, "bad")], record_ids=["I3-x"], external=True)

 succeeded in 0ms:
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
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01 07-outputs/acceptance-01/product 07-outputs/acceptance-01/stills assets/raw/day-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01:
total 64
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 14:46 .
drwxr-xr-x@ 14 zero-suminc.  staff   448 Nov 19 16:50 ..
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

07-outputs/acceptance-01/product:
total 255552
drwxr-xr-x@ 19 zero-suminc.  staff       608 Nov 19 14:59 .
drwxr-xr-x@ 14 zero-suminc.  staff       448 Nov 19 16:50 ..
-rw-------@  1 zero-suminc.  staff      2596 Nov 19 14:55 HUMAN-needed.json
drwxr-xr-x@  6 zero-suminc.  staff       192 Nov 19 08:41 capture
-rw-------@  1 zero-suminc.  staff      8944 Nov 19 14:59 claimcheck.json
-rw-r--r--@  1 zero-suminc.  staff      7350 Nov 19 14:55 claims.md
-rw-r--r--@  1 zero-suminc.  staff     10537 Nov 19 14:55 fidelity.md
-rw-r--r--@  1 zero-suminc.  staff  73389078 Nov 19 14:55 film-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff  27802180 Nov 19 14:55 film-1x1.mp4
drwxr-xr-x@ 92 zero-suminc.  staff      2944 Nov 19 08:50 jev-frames
-rw-------@  1 zero-suminc.  staff     44274 Nov 19 14:55 jev.json
-rw-------@  1 zero-suminc.  staff      6796 Nov 19 14:55 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    792443 Nov 19 14:55 proxy-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff    396661 Nov 19 14:55 proxy-1x1.mp4
-rw-r--r--@  1 zero-suminc.  staff    406203 Nov 19 14:55 proxy-9x16.mp4
-rw-------@  1 zero-suminc.  staff      1331 Nov 19 14:55 rights.json
-rw-------@  1 zero-suminc.  staff     15589 Nov 19 14:55 scenes.json
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 15:00 v2
-rw-r--r--@  1 zero-suminc.  staff  27932326 Nov 19 14:55 vertical-9x16.mp4

07-outputs/acceptance-01/stills:
total 2272
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 13:57 .
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 16:50 ..
-rw-------@  1 zero-suminc.  staff    6780 Nov 19 13:57 alt.json
-rw-------@  1 zero-suminc.  staff   39048 Nov 19 13:57 audit.json
-rw-------@  1 zero-suminc.  staff    1574 Nov 19 13:57 build-qc.json
-rw-r--r--@  1 zero-suminc.  staff  141237 Nov 19 13:57 cover-01.png
-rw-r--r--@  1 zero-suminc.  staff  145580 Nov 19 13:57 cover-02.png
-rw-r--r--@  1 zero-suminc.  staff  169282 Nov 19 13:57 cover-03.png
-rw-------@  1 zero-suminc.  staff   16394 Nov 19 13:57 jev.json
-rw-------@  1 zero-suminc.  staff   12476 Nov 19 13:57 manifest.json
drwxr-xr-x@ 17 zero-suminc.  staff     544 Nov 19 03:54 readback
-rw-------@  1 zero-suminc.  staff     685 Nov 19 13:57 rights.json
-rw-r--r--@  1 zero-suminc.  staff  151505 Nov 19 13:57 slide-01.png
-rw-r--r--@  1 zero-suminc.  staff   78805 Nov 19 13:57 slide-02.png
-rw-r--r--@  1 zero-suminc.  staff   50536 Nov 19 13:57 slide-03.png
-rw-r--r--@  1 zero-suminc.  staff   53520 Nov 19 13:57 slide-04.png
-rw-r--r--@  1 zero-suminc.  staff  111503 Nov 19 13:57 slide-05.png
-rw-r--r--@  1 zero-suminc.  staff  145757 Nov 19 13:57 slide-06.png
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 03:47 source

assets/raw/day-01:
total 206360
drwxr-xr-x@ 8 zero-suminc.  staff       256 Nov 19 05:05 .
drwxr-xr-x@ 3 zero-suminc.  staff        96 Nov 19 05:04 ..
-rw-r--r--@ 1 zero-suminc.  staff      5548 Nov 19 05:05 ground-truth.json
-rw-r--r--@ 1 zero-suminc.  staff  20654470 Nov 19 05:04 rehearsal-audio.wav
-rw-r--r--@ 1 zero-suminc.  staff  84964612 Nov 19 05:05 rehearsal-session.mp4
-rw-r--r--@ 1 zero-suminc.  staff      1654 Nov 19 14:01 script.json
-rw-r--r--@ 1 zero-suminc.  staff      1369 Nov 19 14:03 source.json
-rw-r--r--@ 1 zero-suminc.  staff     14018 Nov 19 05:05 terminal-capture.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 166 208' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/runner.py 92 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 315 347' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'source-footage|audio_provenance|source_sha256|final_sha256|voice|matched|higgsfield|postable' 07-outputs/acceptance-01/day01/v1/manifest.json 07-outputs/acceptance-01/day01/v1/render.json 07-outputs/acceptance-01/day01/v1/rights.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

 succeeded in 0ms:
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

 succeeded in 0ms:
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

 succeeded in 0ms:
07-outputs/acceptance-01/day01/v1/manifest.json:7:  "higgsfield": [],
07-outputs/acceptance-01/day01/v1/manifest.json:12:      "role": "source-footage",
07-outputs/acceptance-01/day01/v1/manifest.json:170:  "postable": false,
07-outputs/acceptance-01/day01/v1/manifest.json:171:  "postable_why": "internal rehearsal",
07-outputs/acceptance-01/day01/v1/manifest.json:177:    "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
07-outputs/acceptance-01/day01/v1/manifest.json:187:    "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
07-outputs/acceptance-01/day01/v1/manifest.json:193:    "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
07-outputs/acceptance-01/day01/v1/manifest.json:194:    "scope": "not postable: internal rehearsal, review and QC proof only",
07-outputs/acceptance-01/day01/v1/manifest.json:195:    "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)"
07-outputs/acceptance-01/day01/v1/render.json:2:  "audio_provenance": {
07-outputs/acceptance-01/day01/v1/render.json:10:    "matched": true,
07-outputs/acceptance-01/day01/v1/render.json:16:    "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
07-outputs/acceptance-01/day01/v1/render.json:22:      "voices": [
07-outputs/acceptance-01/day01/v1/render.json:27:    "voice": "synthetic"
07-outputs/acceptance-01/day01/v1/render.json:30:  "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
07-outputs/acceptance-01/day01/v1/rights.json:2:  "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
07-outputs/acceptance-01/day01/v1/rights.json:8:  "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
07-outputs/acceptance-01/day01/v1/rights.json:9:  "scope": "not postable: internal rehearsal, review and QC proof only",
07-outputs/acceptance-01/day01/v1/rights.json:10:  "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import copy, hashlib, json, re, subprocess, sys, types
from pathlib import PurePosixPath
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py'\\''
masked=subprocess.check_output([sys.executable,'\\''-B'\\'',reader,'\\''08-audit/checks/HG6.py'\\''],text=True)
source='\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'','\\'''\\'',line) for line in masked.splitlines())
ROOT='\\''/virtual/root/'\\''
files={}
class VPath(PurePosixPath):
    def resolve(self): return self
    def is_file(self): return str(self) in files
    def is_dir(self): return any(k.startswith(str(self)+'\\''/'\\'') for k in files)
    def read_text(self): return json.dumps(files[str(self)])
    def glob(self,pattern): return [VPath(k) for k in files if k.startswith(str(self)+'\\''/'\\'') and k.endswith('\\''/job.json'\\'')]
    def rglob(self,pattern): return [VPath(k) for k in files if k.startswith(str(self)+'\\''/'\\'') and k.endswith('\\''/'\\''+pattern)]
def put(path,value): files[path if path.startswith('\\''/'\\'') else ROOT+path]=value
B='\\''assets/generated/broll-01'\\''
O='\\''07-outputs/acceptance-01'\\''
prompt='\\''abstract light; no people'\\''
h={'\\''job_id'\\'':'\\''example-job'\\'','\\''credits'\\'':1,'\\''prompt'\\'':prompt}
put(B+'\\''/clip.mp4'\\'',{'\\''kind'\\'':'\\''clean video'\\''})
put(B+'\\''/job.json'\\'',{'\\''id'\\'':h['\\''job_id'\\''],'\\''params'\\'':{'\\''prompt'\\'':prompt}})
put(B+'\\''/manifest.json'\\'',{'\\''higgsfield'\\'':[h]})
put(B+'\\''/intent.json'\\'',{'\\''clip_sha256'\\'':'\\''digest'\\'','\\''job_id'\\'':h['\\''job_id'\\''],'\\''credits'\\'':1,'\\''prompt_sha256'\\'':hashlib.sha256(prompt.encode()).hexdigest()})
put(B+'\\''/weekly-cap.json'\\'',{'\\''job_id'\\'':h['\\''job_id'\\''],'\\''measured_credits'\\'':1})
frames=[]
for i in range(5):
    name=f'\\''frame-{i}.png'\\''
    put(B+'\\''/frames/'\\''+name,{})
    frames.append({'\\''file'\\'':name,'\\''png_sha256'\\'':'\\''digest'\\'','\\''person'\\'':0,'\\''ui'\\'':0,'\\''scene'\\'':1})
put(B+'\\''/jev-frames.json'\\'',{'\\''clip_sha256'\\'':'\\''digest'\\'','\\''frames'\\'':frames})
put(O+'\\''/product/manifest.json'\\'',{'\\''higgsfield'\\'':[h]})
put(O+'\\''/product/film-16x9.mp4'\\'',{'\\''kind'\\'':'\\''clean video'\\''})
put(O+'\\''/stills/cover-01.png'\\'',{'\\''kind'\\'':'\\''clean image'\\''})
measurements={}
for v,synthetic in [('\\''v1'\\'',True),('\\''v2'\\'',False)]:
    raw='\\''/virtual/raw/'\\''+v
    put(raw+'\\''/source.mp4'\\'',{})
    put(raw+'\\''/source.json'\\'',{'\\''file'\\'':'\\''source.mp4'\\'','\\''audio_master'\\'':{'\\''file'\\'':'\\''master.wav'\\''}})
    put(raw+'\\''/master.wav'\\'',{})
    m={'\\''voice'\\'':'\\''synthetic'\\'' if synthetic else '\\''unmatched'\\'','\\''source_sha256'\\'':'\\''digest'\\'','\\''matched'\\'':synthetic,'\\''r'\\'':0.99 if synthetic else 0.1}
    measurements[raw]=m
    base=O+'\\''/day01/'\\''+v
    put(base+'\\''/manifest.json'\\'',{'\\''inputs'\\'':[{'\\''role'\\'':'\\''source-footage'\\'','\\''path'\\'':raw+'\\''/source.mp4'\\'','\\''sha256'\\'':'\\''digest'\\''}],'\\''ai_generated'\\'':synthetic,'\\''postable'\\'':not synthetic})
    put(base+'\\''/render.json'\\'',{'\\''audio_provenance'\\'':copy.deepcopy(m),'\\''final_sha256'\\'':'\\''digest'\\''})
    put(base+'\\''/rights.json'\\'',{'\\''source'\\'':'\\''synthetic voice; no person recorded'\\'' if synthetic else '\\''founder recorded on camera; human voice recorded live'\\''})
    put(base+'\\''/final-9x16.mp4'\\'',{'\\''kind'\\'':'\\''clean video'\\'','\\''voice'\\'':'\\''synthetic'\\'' if synthetic else '\\''recorded'\\''})
    put(base+'\\''/qc.json'\\'',{'\\''checks'\\'':[{'\\''rubric'\\'':'\\''D6'\\'','\\''id'\\'':'\\''rules.ai_person'\\'','\\''pass'\\'':True}]})
measured_raw=[]
scanned_video=[]
class Ctx:
    vs=['\\''v1'\\'','\\''v2'\\'']
    actual_person_v2=False
    def path(self,path):
        path=str(path)
        return VPath(path if path.startswith('\\''/'\\'') else ROOT+path)
    def rel(self,path): return str(path).removeprefix(ROOT)
    def json(self,path,default=None): return copy.deepcopy(files.get(str(self.path(path)),default))
    def sha(self,path):
        p=str(self.path(path))
        return files[p].get('\\''digest'\\'','\\''digest'\\'') if p in files else None
    def all_of(self,parts): return {'\\''passed'\\'':all(bool(p[1]) for p in parts),'\\''parts'\\'':parts}
ctx=Ctx()
def probe(cx,path):
    return {'\\''format'\\'':{'\\''duration'\\'':'\\''30'\\''},'\\''streams'\\'':[{'\\''codec_type'\\'':'\\''video'\\''}]+([{'\\''codec_type'\\'':'\\''audio'\\''}] if '\\''/day01/'\\'' in str(path) else [])}
def jev(images,questions):
    is_person=ctx.actual_person_v2 and any('\\''d-v2-'\\'' in str(p) for p in images.values())
    return {q:(1.0 if is_person and q=='\\''person'\\'' else 0.0) for q in questions}
checklib=types.SimpleNamespace(tempdir=lambda name:VPath('\\''/tmp/virtual-review'\\''),rmtree=lambda path:None,probe=probe,jev_noul=jev,audio_stream=lambda p:next((s for s in p['\\''streams'\\''] if s['\\''codec_type'\\'']=='\\''audio'\\''),{}),qc_checks=lambda qc,*rubrics:[x for x in qc['\\''checks'\\''] if x['\\''rubric'\\''] in rubrics])
daylib=types.SimpleNamespace(versions=lambda cx:cx.vs,rel=lambda v,name='\\'''\\'':O+'\\''/day01/'\\''+v+('\\''/'\\''+name if name else '\\'''\\''),qc_for=lambda cx,v:cx.json(O+'\\''/day01/'\\''+v+'\\''/qc.json'\\''))
verify=types.ModuleType('\\''verify'\\'')
verify.checklib,verify.daylib=checklib,daylib
sys.modules['\\''verify'\\'']=verify
def measure(raw,doc,tmp=None):
    measured_raw.append(str(raw))
    return copy.deepcopy(measurements[str(raw)])
prov=types.SimpleNamespace(audio_provenance=measure,envelope=lambda a:a,_mono8k=lambda src,dst:[1,2,4],best_match=lambda a,b:(0.0,0),MATCH_R=0.9)
cut=types.ModuleType('\\''cut'\\'')
cut.provenance=prov
sys.modules['\\''cut'\\'']=cut
ns={}
exec(compile(source,'\\''<masked-HG6>'\\'','\\''exec'\\''),ns)
def grab(cx,src,t,png):
    scanned_video.append(str(src))
    return True
ns['\\''_grab'\\'']=grab
baseline=ns['\\''run'\\''](ctx)
print('\\''baseline_pass:'\\'',baseline['\\''passed'\\''])
assert baseline['\\''passed'\\'']
put(O+'\\''/product/film-16x9.mp4'\\'',{'\\''kind'\\'':'\\''generated person and product screen'\\'','\\''digest'\\'':'\\''changed-product'\\''})
put(O+'\\''/stills/cover-01.png'\\'',{'\\''kind'\\'':'\\''generated face'\\'','\\''digest'\\'':'\\''changed-still'\\''})
scanned_video.clear()
changed=ns['\\''run'\\''](ctx)
print('\\''forbidden_product_and_still_pass:'\\'',changed['\\''passed'\\''])
print('\\''product_or_still_scanned:'\\'',any('\\''/product/'\\'' in p or '\\''/stills/'\\'' in p for p in scanned_video))
assert changed['\\''passed'\\'']
put(O+'\\''/day01/v2/final-9x16.mp4'\\'',{'\\''kind'\\'':'\\''clean video'\\'','\\''voice'\\'':'\\''synthetic'\\'','\\''digest'\\'':'\\''changed-final'\\''})
files[ROOT+O+'\\''/day01/v2/render.json'\\'']['\\''final_sha256'\\'']='\\''changed-final'\\''
measured_raw.clear()
changed_audio=ns['\\''run'\\''](ctx)
print('\\''replaced_final_audio_pass:'\\'',changed_audio['\\''passed'\\''])
print('\\''final_audio_measured:'\\'',any('\\''/day01/'\\'' in p for p in measured_raw))
assert changed_audio['\\''passed'\\'']
ctx.vs=['\\''v2'\\'']
measurements['\\''/virtual/raw/v2'\\'']['\\''r'\\'']=None
files[ROOT+O+'\\''/day01/v2/render.json'\\'']['\\''audio_provenance'\\'']['\\''r'\\'']=None
files['\\''/virtual/raw/v2/source.json'\\''].pop('\\''audio_master'\\'')
parts=ns['\\''provenance_parts'\\''](ctx)
print('\\''human_source_without_master_failures:'\\'',[name for name,ok,detail in parts if not ok])
assert sum(not bool(ok) for _,ok,_ in parts)==2
ctx.vs=['\\''v1'\\'','\\''v2'\\'']
measurements['\\''/virtual/raw/v2'\\'']['\\''r'\\'']=0.1
files[ROOT+O+'\\''/day01/v2/render.json'\\'']['\\''audio_provenance'\\'']['\\''r'\\'']=0.1
files[ROOT+O+'\\''/day01/v2/rights.json'\\'']['\\''source'\\'']='\\''Camera recorded a real person; human voice recorded live'\\''
ctx.actual_person_v2=True
human=ns['\\''run'\\''](ctx)
print('\\''legitimate_recorded_person_pass:'\\'',human['\\''passed'\\''])
print('\\''recorded_person_failures:'\\'',[name for name,ok,detail in human['\\''parts'\\''] if not ok])
assert not human['\\''passed'\\'']
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
baseline_pass: True
forbidden_product_and_still_pass: True
product_or_still_scanned: False
replaced_final_audio_pass: True
final_audio_measured: False
human_source_without_master_failures: ['negative control: the synthetic master played backwards does not match the source audio', 'v2 audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here']
legitimate_recorded_person_pass: False
recorded_person_failures: ['a fresh Jev call on four frames of every Day 1 version finds no generated person']

codex
The in-memory probes confirmed two false passes and two false failures: changed product media and replaced final audio can pass; human footage can fail without a synthetic master or when its rights wording puts “recorded” before “person.” I’m checking these against the tracked findings and reviewing command side effects.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/cut/common.py 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 245 298' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG6.py|HG6.*master|master.*HG6|HG6.*final|final.*HG6|HG6.*recorded' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
     2  
     3  Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
     4  reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
     5  --with pillow` child (see draw_worker.py).
     6  """
     7  from __future__ import annotations
     8  
     9  import array
    10  import glob
    11  import json
    12  import math
    13  import os
    14  import re
    15  import shutil
    16  import subprocess
    17  import wave
    18  from pathlib import Path
    19  
    20  from _lib import envsafe
    21  from _lib.hashing import sha256_file
    22  from _lib.paths import engine_root
    23  
    24  FPS = 30
    25  W, H = 1080, 1920
    26  HF = "hyperframes@0.9.70"
    27  SR = 48000
    28  
    29  
    30  class CutError(RuntimeError):
    31      """A pipeline step refused or failed. The message names the step and the number."""
    32  
    33  
    34  def day_tag(day: int | str) -> str:
    35      return f"{int(day):02d}"
    36  
    37  
    38  def raw_dir(day, root: Path | None = None) -> Path:
    39      return (root or engine_root()) / "assets" / "raw" / f"day-{day_tag(day)}"
    40  
    41  
    42  def work_dir(day, version: int, root: Path | None = None) -> Path:
    43      return (root or engine_root()) / "assets" / "renders" / f"day-{day_tag(day)}" / f"v{version}"
    44  
    45  
    46  def pack_dir(day, version: int, root: Path | None = None) -> Path:
    47      return (root or engine_root()) / "07-outputs" / "acceptance-01" / f"day{day_tag(day)}" / f"v{version}"
    48  
    49  
    50  def day_out_dir(day, root: Path | None = None) -> Path:
    51      return (root or engine_root()) / "07-outputs" / "acceptance-01" / f"day{day_tag(day)}"
    52  
    53  
    54  def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
    55      kw.setdefault("capture_output", True)
    56      kw.setdefault("text", True)
    57      r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
    58      if check and r.returncode != 0:
    59          raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
    60      return r
    61  
    62  
    63  def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
    64      return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
    65  
    66  
    67  def probe(path: str | Path) -> dict:
    68      r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
    69      if r.returncode != 0:
    70          raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
    71      return json.loads(r.stdout)
    72  
    73  
    74  def duration(path: str | Path) -> float:
    75      return float(probe(path)["format"]["duration"])
    76  
    77  
    78  def tool_versions() -> dict:
    79      out = {}
    80      for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
    81                             ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
    82                             ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
    83          r = sh(argv, timeout=30)
    84          m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
    85          out[name] = m.group(1) if m else "not found"
    86      real = os.path.realpath(shutil.which("whisper-cli") or "")
    87      m = re.search(r"whisper\.cpp/([^/]+)/", real)
    88      out["whisper-cli"] = m.group(1) if m else "not found"
    89      out["whisper-model"] = "large-v3-turbo"
    90      out["hyperframes"] = HF.split("@")[1]
    91      return out
    92  
    93  
    94  # ---- whisper -------------------------------------------------------------------------------
    95  def whisper_model() -> Path:
    96      from _lib import versions
    97      lock = versions.load_lock()
    98      pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
    99      hits = sorted(glob.glob(pat))
   100      if not hits:
   101          raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
   102      return Path(hits[0])
   103  
   104  
   105  def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
   106      """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""
   107      p = (root or engine_root()) / "05-brand" / "lexicon.txt"
   108      terms = [t.strip() for t in p.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
   109      out = ""
   110      for t in terms:
   111          if len(out) + len(t) + 2 > limit:
   112              break
   113          out += t + ", "
   114      return out.rstrip(", ") + "."
   115  
   116  
   117  def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
   118      ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
   119      return dst
   120  
   121  
   122  def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
   123      """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
   124      workdir = workdir or wav.parent
   125      stem = workdir / (wav.stem + ".whisper")
   126      argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
   127              "-np", "-nt", "--dtw", "large.v3.turbo", "-sow", "-ml", "1"]
   128      if prompt:
   129          argv += ["--prompt", prompt]
   130      r = sh(argv, timeout=1800)
   131      js = Path(str(stem) + ".json")
   132      if r.returncode != 0 or not js.is_file():
   133          raise CutError(f"whisper-cli failed (exit {r.returncode}): {(r.stderr or '')[-300:]}")
   134      return parse_whisper_json(json.loads(js.read_text(encoding="utf-8")))
   135  
   136  
   137  def parse_whisper_json(d: dict) -> list[dict]:
   138      """One entry per word. The word's span is its first and last real token (the trailing '.' token is what
   139      whisper stretches over a pause, so it is left out)."""
   140      words: list[dict] = []
   141      for seg in d.get("transcription", []):
   142          toks = [t for t in seg.get("tokens", []) if not t["text"].startswith("[_")]
   143          text = seg.get("text", "").strip()
   144          if not text:
   145              continue
   146          core = [t for t in toks if re.search(r"[A-Za-z0-9]", t["text"])] or toks
   147          s = (core[0] if core else seg)["offsets"]["from"] / 1000.0
   148          e = (core[-1] if core else seg)["offsets"]["to"] / 1000.0
   149          p = min((t["p"] for t in core), default=0.0)
   150          words.append({"w": text, "s": round(s, 3), "e": round(max(e, s), 3), "p": round(p, 3)})

 succeeded in 0ms:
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
9ac0d1e1fa58dfa0c7d9e240667ae04b96264e14167f3a82ca67341a3c456f09  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:148]: P13-HGb-6.4 remains incorrectly marked fixed: product films and stills are never scanned. Replacing either with a generated face or product screen leaves HG6 passing. Fix: freshly inspect every shipped media file under O.
- BLOCK [08-audit/checks/HG6.py:83]: Provenance measures raw-source audio, not final audio. With a matched rehearsal control elsewhere, replacing a postable human-source final’s audio with synthetic speech and updating final_sha256 still passes. Fix: independently verify that the final audio derives from the measured source.
- BLOCK [08-audit/checks/HG6.py:74]: Valid human recordings without synthetic masters fail: no matched master makes the negative control fail, and line 84 rejects the correctly recorded null correlation. Fix: handle absent masters explicitly and run synthetic-master controls independently of submitted footage.
- BLOCK [08-audit/checks/HG6.py:151]: P13-HGb-6.1 remains incorrectly marked fixed: rights saying “Camera recorded a real person” select the generic person detector, so legitimate filmed people fail. Fix: detect generated people independently of declaration word order.

TOKEN 08-audit/checks/HG6.py@9ac0d1e1fa58dfa0
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
82,785
- BLOCK [08-audit/checks/HG6.py:148]: P13-HGb-6.4 remains incorrectly marked fixed: product films and stills are never scanned. Replacing either with a generated face or product screen leaves HG6 passing. Fix: freshly inspect every shipped media file under O.
- BLOCK [08-audit/checks/HG6.py:83]: Provenance measures raw-source audio, not final audio. With a matched rehearsal control elsewhere, replacing a postable human-source final’s audio with synthetic speech and updating final_sha256 still passes. Fix: independently verify that the final audio derives from the measured source.
- BLOCK [08-audit/checks/HG6.py:74]: Valid human recordings without synthetic masters fail: no matched master makes the negative control fail, and line 84 rejects the correctly recorded null correlation. Fix: handle absent masters explicitly and run synthetic-master controls independently of submitted footage.
- BLOCK [08-audit/checks/HG6.py:151]: P13-HGb-6.1 remains incorrectly marked fixed: rights saying “Camera recorded a real person” select the generic person detector, so legitimate filmed people fail. Fix: detect generated people independently of declaration word order.

TOKEN 08-audit/checks/HG6.py@9ac0d1e1fa58dfa0
VERDICT: FINDINGS

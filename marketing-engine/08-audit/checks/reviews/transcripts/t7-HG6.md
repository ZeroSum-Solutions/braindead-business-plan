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
session id: 01a1f9a7-58d8-7932-84c3-697611d28f64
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
I’ll read HG6, its rubric row, the verifier framework, and tracked findings through the masking reader, then check any suspected defect against the code.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../../../plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../../../plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md'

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

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HG-6|HG 6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

 succeeded in 48ms:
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

 succeeded in 124ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import json
     4  import math
     5  import os
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from pathlib import Path
    11  
    12  from verify import checklib, daylib
    13  
    14  B = "assets/generated/broll-01"
    15  O = "07-outputs/acceptance-01"
    16  Q = {
    17      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    18      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    19      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    20      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    21  }
    22  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    23  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    24  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    25  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    26  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    27  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    28  
    29  
    30  def _num(x):
    31      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    32  
    33  
    34  def contained(ctx, path):
    35      return any(base.resolve() in Path(path).resolve().parents for base in (ctx.root, ctx.path("assets")))
    36  
    37  
    38  def _grab(ctx, src, t, png):
    39      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    40      return c.ok and png.is_file() and png.stat().st_size > 0
    41  
    42  
    43  def _source(ctx, pack, man):
    44      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    45      if len(inputs) != 1 or not inputs[0].get("path"):
    46          raise ValueError("one hashed source-footage input is required")
    47      sp = inputs[0]
    48      path = Path(os.path.abspath(pack / sp["path"]))
    49      src = path.resolve()
    50      sha = ctx.sha(src)
    51      if not contained(ctx, src) or not sha or sha != sp.get("sha256"):
    52          raise ValueError("source footage is missing, outside the engine/assets root or changed")
    53      doc = ctx.json(src.parent / "source.json", {}) or {}
    54      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    55          raise ValueError("source.json path and hash must identify the verified source-footage input")
    56      master = doc.get("audio_master")
    57      if master is not None:
    58          if not isinstance(master, dict) or not master.get("file"):
    59              raise ValueError("invalid synthetic master record")
    60          mpath = src.parent / master["file"]
    61          msha = ctx.sha(mpath)
    62          if not contained(ctx, mpath) or not msha or msha != master.get("sha256"):
    63              raise ValueError("synthetic master missing or changed")
    64      return src, doc
    65  
    66  
    67  def _ff(ctx, args):
    68      argv = []
    69      for arg in map(str, args):
    70          if arg == "-i":
    71              argv += ["-protocol_whitelist", "file,pipe"]
    72          argv.append(arg)
    73      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    74      if not c.ok:
    75          raise ValueError("media replay or decode failed")
    76      return c.out
    77  
    78  
    79  def same_audio(ctx, expected, final):
    80      hashes, formats = [], []
    81      for path in (expected, final):
    82          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    83          if len(streams) != 1:
    84              raise ValueError("exactly one verified audio stream is required")
    85          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    86          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    87          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    88          if h is None:
    89              raise ValueError("no decoded audio hash")
    90          hashes.append(h.group(1))
    91      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    92          raise ValueError("delivered audio differs from the independently replayed source and edit")
    93  
    94  
    95  def video_digest(ctx, path):
    96      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
    97      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
    98          raise ValueError("exactly one decodable video stream is required for lineage")
    99      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
   100                      "-f", "hash", "-hash", "sha256", "-"])
   101      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   102      if match is None:
   103          raise ValueError("no decoded video hash")
   104      return streams[0]["width"], streams[0]["height"], match.group(1)
   105  
   106  
   107  REPLAY = '''import json, os, sys
   108  from pathlib import Path
   109  sys.path.insert(0, sys.argv[1])
   110  from cut import ingest, render, recipes, run, sensitive
   111  from product import render as product, music
   112  def offline(fn):
   113      def call(argv, *args, **kw):
   114          if argv[:2] == ['uv', 'run']:
   115              argv = [sys.executable, *argv[argv.index('python') + 1:]]
   116          elif argv[:3] == ['npx', '--yes', render.cm.HF]:
   117              argv = ['node', os.environ['HG6_HF_BIN'], *argv[3:]]
   118          return fn(argv, *args, **kw)
   119      return call
   120  render.cm.sh = offline(render.cm.sh)
   121  product.procs.run = offline(product.procs.run)
   122  root = Path.cwd()
   123  spec = json.loads((root / 'replay.json').read_text())
   124  out = root / 'out'
   125  out.mkdir()
   126  if spec['pipeline'] == 'cut':
   127      i = ingest.ingest(1, root / 'ingest', root)
   128      edl, inp, red = (spec[k] for k in ('edl', 'inputs', 'redactions'))
   129      plan = render.make_plan(inp['day'], inp['total'], edl, inp['hook'], run.display_question(inp['question']),
   130                              recipe=recipes.selectable_format(inp['recipe']['id']), boxes=bool(inp['script'].get('boxes', True)))
   131      def masker(clip):
   132          return sensitive.apply_masks(clip, root / 'masked.mp4', red['masks']) if red['masks'] else clip
   133      render.render_final(edl, plan, Path(i['video']), Path(i['audio48']), root / 'work', out / 'final-9x16.mp4', masker=masker)
   134      if spec.get('excerpts') is not None:
   135          ivs, _ = run.excerpt_intervals(edl, i['duration_s'])
   136          v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   137          a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   138          cat = ''.join(f'[v{k}][a{k}]' for k in range(len(ivs))) + f'concat=n={len(ivs)}:v=1:a=1[v][a]'
   139          full = root / 'excerpts.mp4'
   140          render.cm.ffmpeg(['-i', i['video'], '-filter_complex', ';'.join(v + a + [cat]), '-map', '[v]', '-map', '[a]',
   141                            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
   142                            '-c:a', 'aac', '-b:a', '96k', str(full)])
   143          masks = spec['excerpts']['scan']['masks']
   144          masked = sensitive.apply_masks(full, root / 'excerpts-masked.mp4', masks, keep_audio=True) if masks else full
   145          run.make_original_proxy(masked, out / 'original-excerpts-360.mp4')
   146  else:
   147      for aspect, fmt in spec['scenes']['formats'].items():
   148          bed = root / (aspect + '.m4a')
   149          music.build_bed(bed, sum(float(s['dur']) for s in fmt['scenes']), root / 'music')
   150          film = out / fmt['render']['output']
   151          product.render_format(aspect, fmt, film, bed, force=True)
   152  '''
   153  
   154  
   155  def bound_doc(ctx, pack, man, name):
   156      path = pack / name
   157      rows = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == name]
   158      if len(rows) != 1 or not ctx.sha(path) or rows[0].get("sha256") != ctx.sha(path):
   159          raise ValueError(f"{name} is missing or changed since the manifest")
   160      doc = ctx.json(path)
   161      if not isinstance(doc, dict):
   162          raise ValueError(f"{name} is not a document")
   163      return doc
   164  
   165  
   166  def native_replay(ctx, pack, man, sources, tmp):
   167      """Replay trusted pipeline code offline; even nested tools can only write scratch."""
   168      if not shutil.which("sandbox-exec"):
   169          raise ValueError("offline render replay requires sandbox-exec")
   170      tmp.mkdir(parents=True)
   171      spec = {"pipeline": man.get("pipeline")}
   172      if spec["pipeline"] == "cut":
   173          src, doc = _source(ctx, pack, man)
   174          if src not in sources:
   175              raise ValueError("cut replay source is not a verified input")
   176          spec.update({k: bound_doc(ctx, pack, man, n) for k, n in
   177                       (("edl", "edl.json"), ("inputs", "inputs.json"), ("redactions", "redactions.json"))})
   178          edl, inp = spec["edl"], spec["inputs"]
   179          if inp.get("source", {}).get("sha256") != ctx.sha(src):
   180              raise ValueError("render inputs do not identify the source")
   181          for sg in edl["segments"]:
   182              if not all(_num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out", "zoom")) \
   183                      or not 0 <= sg["src_in"] < sg["src_out"] or sg["zoom"] <= 0:
   184                  raise ValueError("invalid declared video transformation")
   185          raw = tmp / "assets/raw/day-01"
   186          raw.mkdir(parents=True)
   187          target = raw / ("source" + src.suffix)
   188          shutil.copyfile(src, target)
   189          (raw / "source.json").write_text(json.dumps(dict(doc, file=target.name)))
   190          ex = pack / "original-excerpts-360.mp4"
   191          spec["excerpts"] = bound_doc(ctx, pack, man, "excerpts.json") if ex.is_file() else None
   192          groups = [spec["redactions"]["masks"]] + ([spec["excerpts"]["scan"]["masks"]] if spec["excerpts"] else [])
   193          for masks in groups:
   194              if not isinstance(masks, list):
   195                  raise ValueError("invalid declared masks")
   196              for m in masks:
   197                  box = m.get("box") if isinstance(m, dict) else None
   198                  if not isinstance(box, list) or len(box) != 4 or not all(_num(x) for x in box) \
   199                          or not 0 <= box[0] < box[2] <= 1080 or not 0 <= box[1] < box[3] <= 1920 \
   200                          or not _num(m.get("t0")) or not _num(m.get("t1")) or not 0 <= m["t0"] < m["t1"]:
   201                      raise ValueError("invalid declared mask geometry or time")
   202      elif spec["pipeline"] == "product":
   203          spec["scenes"] = bound_doc(ctx, pack, man, "scenes.json")
   204          for aspect, fmt in spec["scenes"]["formats"].items():
   205              if aspect not in ("16x9", "9x16", "1x1"):
   206                  raise ValueError("unknown product aspect")
   207              name = fmt["render"]["output"]
   208              if not isinstance(name, str) or Path(name).name != name or Path(name).suffix.lower() not in VIDEO:
   209                  raise ValueError("product film must be local to its pack")
   210              for k, sg in enumerate(fmt["scenes"]):
   211                  if sg["kind"] == "hook":
   212                      f = sg.get("footage")
   213                      src = ctx.path(f["files"][aspect] if f else f"{B}/clip.mp4").resolve()
   214                      if src not in sources or not contained(ctx, src) or (f and f.get("sha256") != ctx.sha(src)):
   215                          raise ValueError("product render hook is not a verified input")
   216                      rel = f"assets/hook-{aspect}-{k}.mp4"
   217                      target = tmp / rel
   218                      target.parent.mkdir(exist_ok=True)
   219                      shutil.copyfile(src, target)
   220                      sg["footage"] = {"files": {aspect: rel}, "sha256": ctx.sha(src)}
   221      else:
   222          raise ValueError("no independent video replay for this pipeline")
   223      for name in ("05-brand", "06-templates"):
   224          shutil.copytree(ctx.path(name), tmp / name)
   225      env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
   226      cache = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
   227                                Path.home()/"Library/Caches/uv") if p.is_dir()), None)
   228      python = None
   229      for p in ([Path(sys.executable)] + sorted((cache / "environments-v2").glob("*/*/bin/python")) if cache else [Path(sys.executable)]):
   230          if any(all((lib / n).exists() for n in ("PIL", "numpy", "fontTools", "brotli.py"))
   231                 for lib in (p.parent.parent / "lib").glob("python*/site-packages")):
   232              python = p
   233              break
   234      for pkg in sorted((Path.home()/".npm/_npx").glob("*/node_modules/hyperframes/package.json")):
   235          doc = ctx.json(pkg, {}) or {}
   236          if doc.get("version") == "0.9.70":
   237              cli = (pkg.parent / doc["bin"]["hyperframes"]).resolve()
   238              if cli.is_relative_to(pkg.parent.resolve()) and cli.is_file():
   239                  ctx.sha(cli)
   240                  env["HG6_HF_BIN"] = str(cli)
   241                  break
   242      if python is None or "HG6_HF_BIN" not in env:
   243          raise ValueError("installed offline render dependencies are missing")
   244      env.update(ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01", PYTHONDONTWRITEBYTECODE="1",
   245                 UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
   246                 UV_PYTHON_INSTALL_DIR=str(Path.home()/".local/share/uv/python"),
   247                 PLAYWRIGHT_BROWSERS_PATH=str(Path.home()/"Library/Caches/ms-playwright"))
   248      deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
   249      profile = tmp / "replay.sb"
   250      profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
   251                         '(allow network-bind network-inbound (local ip "localhost:*"))'
   252                         f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))'
   253                         f'(allow file-write* (subpath {json.dumps(str(tmp.resolve()))}) (literal "/dev/null"))')
   254      (tmp / "replay.json").write_text(json.dumps(spec))
   255      child = tmp / "replay.py"
   256      child.write_text(REPLAY)
   257      c = ctx.sh(["sandbox-exec", "-f", str(profile), str(python), str(child), str(ctx.path("03-pipelines"))],
   258                 cwd=tmp, env=env, timeout=1200, cache=False)
   259      if not c.ok:
   260          raise ValueError("independent offline video render failed")
   261      return tmp / "out"
   262  
   263  
   264  def recorded_phone(ctx, pack, man, rights):
   265      try:
   266          _, doc = _source(ctx, pack, man)
   267      except (ValueError, OSError, TypeError):
   268          return False
   269      consent = doc.get("consent_source")
   270      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   271              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   272              and rights.get("source") == "team member phone footage"
   273              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   274  
   275  
   276  def delivered_audio(ctx, src, pack, man, report, tmp):
   277      from cut import ingest, render
   278      tmp.mkdir(parents=True, exist_ok=True)
   279      edlpath = pack / "edl.json"
   280      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   281      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   282          raise ValueError("EDL missing or changed since the manifest")
   283      edl = ctx.json(edlpath, {}) or {}
   284      segments, at = edl.get("segments"), 0.
   285      if not isinstance(segments, list) or not segments:
   286          raise ValueError("no source cuts")
   287      for sg in segments:
   288          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   289          end = sg.get("audio_until", stop)
   290          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   291                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   292              raise ValueError("invalid source cut times")
   293          at = out_out
   294      ln = report.get("loudnorm") or {}
   295      tp = ln.get("target_tp")
   296      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   297          raise ValueError("invalid loudnorm targets")
   298      pr = checklib.probe(ctx, src)
   299      if not pr or not checklib.audio_stream(pr):
   300          raise ValueError("source has no decodable audio")
   301      audio = src
   302      if not ingest._video_ok(pr):
   303          audio = tmp / "ingest.m4a"
   304          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   305      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   306      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   307      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   308      render.loudnorm(cut, norm, tp=tp)
   309      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   310      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   311      same_audio(ctx, expected, final)
   312      return audio
   313  
   314  
   315  def owner(ctx, path):
   316      base = ctx.O
   317      if base not in path.parents:
   318          return None
   319      for pack in path.parents:
   320          if (pack / "manifest.json").is_file():
   321              return pack
   322          if pack == base:
   323              break
   324      return None
   325  
   326  
   327  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   328      from cut import run as cutrun
   329      from product import music
   330      parts, beds = [], {}
   331      for i, (path, pr) in enumerate(media):
   332          try:
   333              if not pr:
   334                  raise ValueError("media cannot be probed; absence of audio is unverified")
   335              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   336              if not streams:
   337                  continue
   338              if len(streams) != 1:
   339                  raise ValueError("additional audio streams have no verified provenance")
   340              pack = owner(ctx, path)
   341              if pack is None:
   342                  raise ValueError("audio has no owning manifest")
   343              man = ctx.json(pack / "manifest.json", {}) or {}
   344              work = tmp / f"shipped-{i}"
   345              work.mkdir()
   346              if pack in packs.values():
   347                  if pack not in replayed:
   348                      raise ValueError("source/final audio replay failed")
   349                  if path == pack / "final-9x16.mp4":
   350                      continue  # already checked by the source/EDL replay
   351                  if path.name == "proxy-480.mp4":
   352                      expected = work / "proxy.m4a"
   353                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   354                  elif path.name == "original-excerpts-360.mp4":
   355                      src = replayed[pack]
   356                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   357                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   358                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   359                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   360                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   361                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   362                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   363                  else:
   364                      raise ValueError("no independent audio replay for this cut output")
   365              elif man.get("pipeline") == "product":
   366                  scenes = pack / "scenes.json"
   367                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   368                             for e in man.get("outputs", []) if isinstance(e, dict)):
   369                      raise ValueError("product scenes are missing or changed")
   370                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   371                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   372                  if len(matches) != 1:
   373                      raise ValueError("audio is not identified by one product render")
   374                  fmt = matches[0]
   375                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   376                  if not _num(duration) or duration <= 0:
   377                      raise ValueError("invalid music duration")
   378                  if duration not in beds:
   379                      ctx.sha(music.__file__)
   380                      bed = tmp / f"bed-{len(beds)}.m4a"
   381                      music.build_bed(bed, duration, tmp / "music")
   382                      beds[duration] = bed
   383                  film = pack / fmt["render"]["output"]
   384                  if film.parent != pack:
   385                      raise ValueError("product film path is outside its pack")
   386                  expected = work / "film.mp4"
   387                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   388                  if path != film:
   389                      encoded = work / "proxy.m4a"
   390                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   391                      expected = encoded
   392              else:
   393                  raise ValueError("no independently replayable audio provenance")
   394              same_audio(ctx, expected, path)
   395              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   396          except Exception as exc:
   397              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   398          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   399      return parts
   400  
   401  
   402  def provenance_parts(ctx):
   403      from cut import provenance as prov
   404      vs = daylib.versions(ctx)
   405      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   406      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.O.rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   407      for p, pr in media:
   408          pack = owner(ctx, p)
   409          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   410              packs[ctx.rel(pack)] = pack
   411      parts, tmp = [], checklib.tempdir("hg6-prov-")
   412      try:
   413          meas, recs, replayed = {}, {}, {}
   414          for v, pack in packs.items():
   415              man = ctx.json(pack / "manifest.json", {}) or {}
   416              try:
   417                  src, doc = _source(ctx, pack, man)
   418                  raw, key = src.parent, str(src)
   419                  if key not in meas:
   420                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   421                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   422                      raise ValueError("measurement differs from verified source footage")
   423                  recs[v] = (meas[key], doc, raw, man)
   424              except Exception as exc:  # a failed measurement never clears provenance
   425                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   426          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   427                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   428                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   429          controls = []
   430          for m, doc, raw, _ in recs.values():
   431              if "error" in m or not doc.get("audio_master"):
   432                  continue
   433              try:
   434                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   435                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   436                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   437                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   438              except Exception as exc:  # noqa: BLE001
   439                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   440          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   441                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   442          for v, pack in packs.items():
   443              r = recs.get(v)
   444              rj = ctx.json(pack / "render.json", {}) or {}
   445              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   446              if not r or "error" in r[0]:
   447                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   448                  continue
   449              m, doc, raw, man = r
   450              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   451                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   452              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   453                      and rec.get("source_file") == m.get("source_file") and corr
   454                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   455              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   456                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   457              try:
   458                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   459                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   460              except Exception as exc:
   461                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   462              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   463              rights = ctx.json(pack / "rights.json", {}) or {}
   464              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   465              says_synth = bool(TTS.search(NEG.sub("", decl)))
   466              if m.get("voice") == "synthetic":
   467                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   468                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   469              else:
   470                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   471                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   472              if man.get("postable") is not False:
   473                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   474              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   475          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   476      finally:
   477          checklib.rmtree(tmp)
   478      return parts
   479  
   480  
   481  def generated(ctx):
   482      base = ctx.path("assets/generated")
   483      candidates = {p.parent for p in base.rglob("*") if p.is_file() and
   484                    (p.suffix.lower() in VIDEO or p.name in ("job.json", "intent.json", "weekly-cap.json"))}
   485      for p in ctx.path("assets").rglob("manifest.json"):
   486          man = ctx.json(p, {}) or {}
   487          if man.get("ai_generated") is True or man.get("higgsfield"):
   488              candidates.add(p.parent)
   489      result = []
   490      for g in sorted(candidates):
   491          clips = generation_videos(g)
   492          man = ctx.json(g / "manifest.json", {}) or {}
   493          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   494              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   495          staged = bool(clips) and not marked
   496          for clip in clips if staged else []:
   497              verified = False
   498              for pack in clip.parents:
   499                  if pack != base and base not in pack.parents:
   500                      break
   501                  try:
   502                      man = ctx.json(pack / "manifest.json", {}) or {}
   503                      if pack == g and (g / "source.json").is_file():
   504                          man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
   505                      src, doc = _source(ctx, pack, man)
   506                      verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   507                                and ctx.sha(src) == ctx.sha(clip)
   508                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   509                  except (ValueError, OSError, TypeError):
   510                      continue
   511                  if verified:
   512                      break
   513              staged = staged and verified
   514          if not staged:
   515              result.append(g)
   516      return result
   517  
   518  
   519  def generation_videos(g):
   520      return sorted(p for p in g.iterdir() if p.is_file() and p.suffix.lower() in VIDEO)
   521  
   522  
   523  def replay_proxy(ctx, src, dst, pipeline):
   524      if pipeline == "cut":
   525          for vb in (650, 480, 340):
   526              _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   527                        "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   528                        "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", dst])
   529              if dst.stat().st_size <= 4_000_000:
   530                  return
   531          raise ValueError("replayed cut proxy exceeds its size limit")
   532      _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
   533                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart", dst])
   534  
   535  
   536  def visual_parts(ctx, tmp):
   537      tmp.mkdir(parents=True, exist_ok=True)
   538      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   539      counts = {k: 0 for k in bad}
   540  
   541      def frames(group, src, times, questions):
   542          counts[group] += 1
   543          ctx.sha(src)
   544          for t in times:
   545              ref = f"hg6-frame-{len(jobs)}"
   546              png = tmp / f"{ref}.png"
   547              if _grab(ctx, src, t, png):
   548                  jobs.append((group, ref, png, questions))
   549              else:
   550                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   551  
   552      for g in generated(ctx):
   553          for clip in generation_videos(g) or [g / "clip.mp4"]:
   554              pr = checklib.probe(ctx, clip) or {}
   555              dur = float((pr.get("format") or {}).get("duration") or 0)
   556              streams = [s.get("codec_type") for s in pr.get("streams", [])]
   557              if streams != ["video"]:
   558                  bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   559              if not _num(dur) or dur <= 0:
   560                  bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   561              else:
   562                  frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   563      for v in daylib.versions(ctx):
   564          q = {k: Q[k] for k in ("genperson", "genui")}
   565          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   566          pr = checklib.probe(ctx, final) or {}
   567          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   568              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   569              continue
   570          dur = float((pr.get("format") or {}).get("duration") or 0)
   571          if not _num(dur) or dur <= 0:
   572              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   573              continue
   574          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   575      base = ctx.O
   576      for p in sorted(base.rglob("*")):
   577          if p.is_symlink() and p.is_dir():
   578              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   579          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   580              continue
   581          pr = checklib.probe(ctx, p) or {}
   582          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   583          if len(streams) != 1:
   584              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   585              continue
   586          vs = streams[0]
   587          duration = float((pr.get("format") or {}).get("duration") or 0)
   588          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   589          if animated and (not _num(duration) or duration <= 0):
   590              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   591              continue
   592          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   593          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   594      with ThreadPoolExecutor(max_workers=6) as ex:
   595          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   596      for (group, ref, _, questions), ans in answers:
   597          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   598              bad[group].append(f"{ref}: flagged or missing Jev answer")
   599      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   600               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   601  
   602  
   603  def job_part(ctx, gens):
   604      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   605      lineage, decoded, by_video, clips = {}, {}, None, {}
   606  
   607      def digest(path):
   608          sha = ctx.sha(path)
   609          if not sha:
   610              raise ValueError("video lineage source is missing")
   611          if sha not in decoded:
   612              decoded[sha] = video_digest(ctx, path)
   613          return decoded[sha]
   614  
   615      for g in gens:
   616          job = ctx.json(g / "job.json", {}) or {}
   617          jid = job.get("id")
   618          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   619              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   620          else:
   621              by_id[jid] = (g, job)
   622          intent = ctx.json(g / "intent.json", {}) or {}
   623          videos = generation_videos(g)
   624          clips[g] = next((p for p in videos if ctx.sha(p) == intent.get("clip_sha256")), g / "clip.mp4")
   625          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(clips[g])
   626          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   627                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256")
   628                and all(contained(ctx, p) and ctx.sha(p) == sha for p in videos))
   629          cap = ctx.json(g / "weekly-cap.json", None)
   630          if cap is not None:
   631              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   632          if not ok:
   633              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   634          if sha:
   635              by_sha.setdefault(sha, set()).add(jid)
   636          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   637          if isinstance(asset, str) and asset:
   638              if asset in by_asset:
   639                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   640              by_asset[asset] = jid
   641      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   642      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   643      for p in manifests:
   644          man = ctx.json(p, {}) or {}
   645          refs = set()
   646          for h in man.get("higgsfield") or []:
   647              n += 1
   648              shipped += p in output_manifests
   649              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   650              if not found:
   651                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   652                  continue
   653              refs.add(h["job_id"])
   654              g, job = found
   655              intent = ctx.json(g / "intent.json", {}) or {}
   656              prompt, credits = h.get("prompt"), h.get("credits")
   657              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   658                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   659              if not ok:
   660                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   661          if p not in output_manifests:
   662              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   663                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   664              continue
   665          used, sources = set(), set()
   666          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   667              if not isinstance(e, dict):
   668                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   669                  continue
   670              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   671              if e.get("asset_id") in by_asset:
   672                  entry_jobs.add(by_asset[e["asset_id"]])
   673              name = e.get("path") or e.get("file")
   674              if isinstance(name, str) and name:
   675                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   676                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   677                  for g in gens:
   678                      if src.resolve() == clips[g].resolve():
   679                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   680                  if src.suffix.lower() in VIDEO or entry_jobs:
   681                      if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   682                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
   683                      elif not entry_jobs:
   684                          try:
   685                              recorded, _ = _source(ctx, p.parent, man)
   686                              if recorded != src.resolve():
   687                                  raise ValueError("video input is not the verified source footage")
   688                              sources.add(recorded)
   689                          except (ValueError, OSError, TypeError):
   690                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   691              if any(j in by_id and e.get("sha256") != ctx.sha(clips[by_id[j][0]]) for j in entry_jobs):
   692                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   693              for j in entry_jobs:
   694                  if j in by_id and contained(ctx, clips[by_id[j][0]]) and e.get("sha256") == ctx.sha(clips[by_id[j][0]]):
   695                      sources.add(clips[by_id[j][0]].resolve())
   696              used.update(entry_jobs)
   697          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   698          used.update(rights.get("job_ids") or [])
   699          if not used <= refs:
   700              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   701          lineage[p.parent] = sources
   702      work = checklib.tempdir("hg6-video-")
   703      verified, renders, pending = set(), {}, set()
   704  
   705      def prove(path):
   706          nonlocal by_video
   707          if path in verified:
   708              return
   709          if path in pending:
   710              raise ValueError("cyclic video provenance")
   711          pending.add(path)
   712          sha, pack = ctx.sha(path), owner(ctx, path)
   713          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   714          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   715                     and (pack / e["path"]).resolve() == path.resolve()]
   716          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha:
   717              raise ValueError("shipped video lacks a contained, uniquely hashed output")
   718          jobs, derived = by_sha.get(sha, set()), False
   719          if not jobs:
   720              if by_video is None:
   721                  by_video = {}
   722                  for g in gens:
   723                      by_video.setdefault(digest(clips[g]), set()).update(by_sha.get(ctx.sha(clips[g]), set()))
   724              jobs = by_video.get(digest(path), set())
   725          derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src) for src in lineage.get(pack, set()))
   726          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   727          if not jobs <= refs:
   728              raise ValueError("shipped generated clip has no owning job reference")
   729          if not derived:
   730              pipeline, film = man.get("pipeline"), None
   731              if pipeline == "cut" and path == pack / "proxy-480.mp4":
   732                  film = pack / "final-9x16.mp4"
   733              elif pipeline == "product":
   734                  scenes = bound_doc(ctx, pack, man, "scenes.json")
   735                  matches = [f for f in scenes["formats"].values() if path.name == f.get("render", {}).get("proxy", {}).get("file")]
   736                  if len(matches) == 1:
   737                      film = pack / matches[0]["render"]["output"]
   738                      if film.parent != pack or path.parent != pack:
   739                          raise ValueError("product proxy/film is outside its pack")
   740              if film:
   741                  prove(film)
   742                  expected = work / f"proxy-{len(verified)}.mp4"
   743                  replay_proxy(ctx, film, expected, pipeline)
   744              else:
   745                  if pack not in renders:
   746                      renders[pack] = None
   747                      renders[pack] = native_replay(ctx, pack, man, lineage.get(pack, set()), work / f"render-{len(renders)}")
   748                  if renders[pack] is None:
   749                      raise ValueError("independent video replay failed for this pack")
   750                  expected = renders[pack] / path.relative_to(pack)
   751              if digest(expected) != digest(path):
   752                  raise ValueError("shipped video differs from independent edit/render replay")
   753          pending.remove(path)
   754          verified.add(path)
   755  
   756      try:
   757          for path in sorted(ctx.O.rglob("*")):
   758              if path.is_file() and path.suffix.lower() in VIDEO:
   759                  try:
   760                      prove(path)
   761                  except Exception as exc:
   762                      bad.append(f"{ctx.rel(path)}: {type(exc).__name__}: {str(exc)[:160]}")
   763      finally:
   764          checklib.rmtree(work)
   765      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   766              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   767  
   768  
   769  def run(ctx):
   770      parts = []
   771      man = ctx.json(f"{B}/manifest.json", {}) or {}
   772      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   773      job = ctx.json(f"{B}/job.json", {}) or {}
   774      intent = ctx.json(f"{B}/intent.json", {}) or {}
   775      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   776      clip_sha = ctx.sha(f"{B}/clip.mp4")
   777      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   778      frames = jf.get("frames", [])
   779      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   780      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   781      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   782                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   783      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   784      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   785      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   786      h = (man.get("higgsfield") or [{}])[0]
   787      prompt = (job.get("params") or {}).get("prompt", "")
   788      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   789                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   790                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   791                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   792      tmp = checklib.tempdir("hg6-")
   793      try:
   794          parts.extend(visual_parts(ctx, tmp))
   795          parts.append(job_part(ctx, generated(ctx)))
   796      finally:
   797          checklib.rmtree(tmp)
   798      voice = []
   799      for v in daylib.versions(ctx):
   800          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   801          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   802          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   803          synth = bool(TTS.search(NEG.sub("", decl)))
   804          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   805              voice.append(f"{v}: synthetic voice not declared or postable")
   806          if m.get("postable") is not False:
   807              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   808              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   809                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   810      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   811      parts.extend(provenance_parts(ctx))
   812      for v in daylib.versions(ctx):
   813          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   814          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   815      return ctx.all_of(parts)

 succeeded in 163ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

codex
I’m using the code review and verification skills to check HG6’s evidence and failure cases. The rubric requires coverage of every shipped file and job, cost, and prompt records for generated clips.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 20ms:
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

 succeeded in 0ms:
     1  #!/usr/bin/env python3
     2  """Print files or search results with every credential-shaped string masked, so a review transcript never holds one.
     3  usage: safe-read.py FILE [START END]        numbered lines
     4         safe-read.py --grep REGEX FILE...    matching lines with file:line prefix"""
     5  import re, sys, importlib.util
     6  ROOT = "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine"
     7  sys.path.insert(0, ROOT + "/03-pipelines")
     8  spec = importlib.util.spec_from_file_location("hg3", ROOT + "/08-audit/checks/HG3.py")
     9  PATS = []
    10  try:
    11      sys.path.insert(0, ROOT + "/08-audit/checks")
    12      hg3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg3)
    13      PATS += list(hg3.PATTERNS.values()) + [hg3.CARD]
    14  except Exception:
    15      pass
    16  from _lib import secrets_scan as ss
    17  PATS += [rx for _, rx in ss.PATTERNS] + [ss._CARD, ss._ASSIGNED, ss._LOOSE, ss._BEARER]
    18  def mask(line):
    19      for rx in PATS:
    20          line = rx.sub(lambda m: "[masked:%d]" % len(m.group(0)), line)
    21      return line
    22  def lines(p):
    23      with open(p, encoding="utf-8", errors="replace") as fh:
    24          for i, ln in enumerate(fh, 1):
    25              yield i, ln.rstrip("\n")
    26  a = sys.argv[1:]
    27  if a and a[0] == "--grep":
    28      rx = re.compile(a[1])
    29      for p in a[2:]:
    30          for i, ln in lines(p):
    31              if rx.search(ln):
    32                  print("%s:%d:%s" % (p, i, mask(ln)[:400]))
    33  else:
    34      s, e = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, 10**9)
    35      for i, ln in lines(a[0]):
    36          if s <= i <= e:
    37              print("%6d  %s" % (i, mask(ln)))

 succeeded in 22ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify 08-audit/checks 03-pipelines/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: 03-pipelines/tests: No such file or directory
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
disposition_migrations.py
findings.py
index.py
masked_read.py
runner.py
tests
vrubric.py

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

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 1 165' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 166 310' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}

 succeeded in 37ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import json
     4  import math
     5  import os
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from pathlib import Path
    11  
    12  from verify import checklib, daylib
    13  
    14  B = "assets/generated/broll-01"
    15  O = "07-outputs/acceptance-01"
    16  Q = {
    17      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    18      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    19      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    20      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    21  }
    22  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    23  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    24  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    25  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    26  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    27  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    28  
    29  
    30  def _num(x):
    31      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    32  
    33  
    34  def contained(ctx, path):
    35      return any(base.resolve() in Path(path).resolve().parents for base in (ctx.root, ctx.path("assets")))
    36  
    37  
    38  def _grab(ctx, src, t, png):
    39      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    40      return c.ok and png.is_file() and png.stat().st_size > 0
    41  
    42  
    43  def _source(ctx, pack, man):
    44      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    45      if len(inputs) != 1 or not inputs[0].get("path"):
    46          raise ValueError("one hashed source-footage input is required")
    47      sp = inputs[0]
    48      path = Path(os.path.abspath(pack / sp["path"]))
    49      src = path.resolve()
    50      sha = ctx.sha(src)
    51      if not contained(ctx, src) or not sha or sha != sp.get("sha256"):
    52          raise ValueError("source footage is missing, outside the engine/assets root or changed")
    53      doc = ctx.json(src.parent / "source.json", {}) or {}
    54      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    55          raise ValueError("source.json path and hash must identify the verified source-footage input")
    56      master = doc.get("audio_master")
    57      if master is not None:
    58          if not isinstance(master, dict) or not master.get("file"):
    59              raise ValueError("invalid synthetic master record")
    60          mpath = src.parent / master["file"]
    61          msha = ctx.sha(mpath)
    62          if not contained(ctx, mpath) or not msha or msha != master.get("sha256"):
    63              raise ValueError("synthetic master missing or changed")
    64      return src, doc
    65  
    66  
    67  def _ff(ctx, args):
    68      argv = []
    69      for arg in map(str, args):
    70          if arg == "-i":
    71              argv += ["-protocol_whitelist", "file,pipe"]
    72          argv.append(arg)
    73      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    74      if not c.ok:
    75          raise ValueError("media replay or decode failed")
    76      return c.out
    77  
    78  
    79  def same_audio(ctx, expected, final):
    80      hashes, formats = [], []
    81      for path in (expected, final):
    82          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    83          if len(streams) != 1:
    84              raise ValueError("exactly one verified audio stream is required")
    85          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    86          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    87          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    88          if h is None:
    89              raise ValueError("no decoded audio hash")
    90          hashes.append(h.group(1))
    91      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    92          raise ValueError("delivered audio differs from the independently replayed source and edit")
    93  
    94  
    95  def video_digest(ctx, path):
    96      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
    97      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
    98          raise ValueError("exactly one decodable video stream is required for lineage")
    99      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
   100                      "-f", "hash", "-hash", "sha256", "-"])
   101      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   102      if match is None:
   103          raise ValueError("no decoded video hash")
   104      return streams[0]["width"], streams[0]["height"], match.group(1)
   105  
   106  
   107  REPLAY = '''import json, os, sys
   108  from pathlib import Path
   109  sys.path.insert(0, sys.argv[1])
   110  from cut import ingest, render, recipes, run, sensitive
   111  from product import render as product, music
   112  def offline(fn):
   113      def call(argv, *args, **kw):
   114          if argv[:2] == ['uv', 'run']:
   115              argv = [sys.executable, *argv[argv.index('python') + 1:]]
   116          elif argv[:3] == ['npx', '--yes', render.cm.HF]:
   117              argv = ['node', os.environ['HG6_HF_BIN'], *argv[3:]]
   118          return fn(argv, *args, **kw)
   119      return call
   120  render.cm.sh = offline(render.cm.sh)
   121  product.procs.run = offline(product.procs.run)
   122  root = Path.cwd()
   123  spec = json.loads((root / 'replay.json').read_text())
   124  out = root / 'out'
   125  out.mkdir()
   126  if spec['pipeline'] == 'cut':
   127      i = ingest.ingest(1, root / 'ingest', root)
   128      edl, inp, red = (spec[k] for k in ('edl', 'inputs', 'redactions'))
   129      plan = render.make_plan(inp['day'], inp['total'], edl, inp['hook'], run.display_question(inp['question']),
   130                              recipe=recipes.selectable_format(inp['recipe']['id']), boxes=bool(inp['script'].get('boxes', True)))
   131      def masker(clip):
   132          return sensitive.apply_masks(clip, root / 'masked.mp4', red['masks']) if red['masks'] else clip
   133      render.render_final(edl, plan, Path(i['video']), Path(i['audio48']), root / 'work', out / 'final-9x16.mp4', masker=masker)
   134      if spec.get('excerpts') is not None:
   135          ivs, _ = run.excerpt_intervals(edl, i['duration_s'])
   136          v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   137          a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   138          cat = ''.join(f'[v{k}][a{k}]' for k in range(len(ivs))) + f'concat=n={len(ivs)}:v=1:a=1[v][a]'
   139          full = root / 'excerpts.mp4'
   140          render.cm.ffmpeg(['-i', i['video'], '-filter_complex', ';'.join(v + a + [cat]), '-map', '[v]', '-map', '[a]',
   141                            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
   142                            '-c:a', 'aac', '-b:a', '96k', str(full)])
   143          masks = spec['excerpts']['scan']['masks']
   144          masked = sensitive.apply_masks(full, root / 'excerpts-masked.mp4', masks, keep_audio=True) if masks else full
   145          run.make_original_proxy(masked, out / 'original-excerpts-360.mp4')
   146  else:
   147      for aspect, fmt in spec['scenes']['formats'].items():
   148          bed = root / (aspect + '.m4a')
   149          music.build_bed(bed, sum(float(s['dur']) for s in fmt['scenes']), root / 'music')
   150          film = out / fmt['render']['output']
   151          product.render_format(aspect, fmt, film, bed, force=True)
   152  '''
   153  
   154  
   155  def bound_doc(ctx, pack, man, name):
   156      path = pack / name
   157      rows = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == name]
   158      if len(rows) != 1 or not ctx.sha(path) or rows[0].get("sha256") != ctx.sha(path):
   159          raise ValueError(f"{name} is missing or changed since the manifest")
   160      doc = ctx.json(path)
   161      if not isinstance(doc, dict):
   162          raise ValueError(f"{name} is not a document")
   163      return doc
   164  
   165  

 succeeded in 41ms:
   166  def native_replay(ctx, pack, man, sources, tmp):
   167      """Replay trusted pipeline code offline; even nested tools can only write scratch."""
   168      if not shutil.which("sandbox-exec"):
   169          raise ValueError("offline render replay requires sandbox-exec")
   170      tmp.mkdir(parents=True)
   171      spec = {"pipeline": man.get("pipeline")}
   172      if spec["pipeline"] == "cut":
   173          src, doc = _source(ctx, pack, man)
   174          if src not in sources:
   175              raise ValueError("cut replay source is not a verified input")
   176          spec.update({k: bound_doc(ctx, pack, man, n) for k, n in
   177                       (("edl", "edl.json"), ("inputs", "inputs.json"), ("redactions", "redactions.json"))})
   178          edl, inp = spec["edl"], spec["inputs"]
   179          if inp.get("source", {}).get("sha256") != ctx.sha(src):
   180              raise ValueError("render inputs do not identify the source")
   181          for sg in edl["segments"]:
   182              if not all(_num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out", "zoom")) \
   183                      or not 0 <= sg["src_in"] < sg["src_out"] or sg["zoom"] <= 0:
   184                  raise ValueError("invalid declared video transformation")
   185          raw = tmp / "assets/raw/day-01"
   186          raw.mkdir(parents=True)
   187          target = raw / ("source" + src.suffix)
   188          shutil.copyfile(src, target)
   189          (raw / "source.json").write_text(json.dumps(dict(doc, file=target.name)))
   190          ex = pack / "original-excerpts-360.mp4"
   191          spec["excerpts"] = bound_doc(ctx, pack, man, "excerpts.json") if ex.is_file() else None
   192          groups = [spec["redactions"]["masks"]] + ([spec["excerpts"]["scan"]["masks"]] if spec["excerpts"] else [])
   193          for masks in groups:
   194              if not isinstance(masks, list):
   195                  raise ValueError("invalid declared masks")
   196              for m in masks:
   197                  box = m.get("box") if isinstance(m, dict) else None
   198                  if not isinstance(box, list) or len(box) != 4 or not all(_num(x) for x in box) \
   199                          or not 0 <= box[0] < box[2] <= 1080 or not 0 <= box[1] < box[3] <= 1920 \
   200                          or not _num(m.get("t0")) or not _num(m.get("t1")) or not 0 <= m["t0"] < m["t1"]:
   201                      raise ValueError("invalid declared mask geometry or time")
   202      elif spec["pipeline"] == "product":
   203          spec["scenes"] = bound_doc(ctx, pack, man, "scenes.json")
   204          for aspect, fmt in spec["scenes"]["formats"].items():
   205              if aspect not in ("16x9", "9x16", "1x1"):
   206                  raise ValueError("unknown product aspect")
   207              name = fmt["render"]["output"]
   208              if not isinstance(name, str) or Path(name).name != name or Path(name).suffix.lower() not in VIDEO:
   209                  raise ValueError("product film must be local to its pack")
   210              for k, sg in enumerate(fmt["scenes"]):
   211                  if sg["kind"] == "hook":
   212                      f = sg.get("footage")
   213                      src = ctx.path(f["files"][aspect] if f else f"{B}/clip.mp4").resolve()
   214                      if src not in sources or not contained(ctx, src) or (f and f.get("sha256") != ctx.sha(src)):
   215                          raise ValueError("product render hook is not a verified input")
   216                      rel = f"assets/hook-{aspect}-{k}.mp4"
   217                      target = tmp / rel
   218                      target.parent.mkdir(exist_ok=True)
   219                      shutil.copyfile(src, target)
   220                      sg["footage"] = {"files": {aspect: rel}, "sha256": ctx.sha(src)}
   221      else:
   222          raise ValueError("no independent video replay for this pipeline")
   223      for name in ("05-brand", "06-templates"):
   224          shutil.copytree(ctx.path(name), tmp / name)
   225      env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
   226      cache = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
   227                                Path.home()/"Library/Caches/uv") if p.is_dir()), None)
   228      python = None
   229      for p in ([Path(sys.executable)] + sorted((cache / "environments-v2").glob("*/*/bin/python")) if cache else [Path(sys.executable)]):
   230          if any(all((lib / n).exists() for n in ("PIL", "numpy", "fontTools", "brotli.py"))
   231                 for lib in (p.parent.parent / "lib").glob("python*/site-packages")):
   232              python = p
   233              break
   234      for pkg in sorted((Path.home()/".npm/_npx").glob("*/node_modules/hyperframes/package.json")):
   235          doc = ctx.json(pkg, {}) or {}
   236          if doc.get("version") == "0.9.70":
   237              cli = (pkg.parent / doc["bin"]["hyperframes"]).resolve()
   238              if cli.is_relative_to(pkg.parent.resolve()) and cli.is_file():
   239                  ctx.sha(cli)
   240                  env["HG6_HF_BIN"] = str(cli)
   241                  break
   242      if python is None or "HG6_HF_BIN" not in env:
   243          raise ValueError("installed offline render dependencies are missing")
   244      env.update(ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01", PYTHONDONTWRITEBYTECODE="1",
   245                 UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
   246                 UV_PYTHON_INSTALL_DIR=str(Path.home()/".local/share/uv/python"),
   247                 PLAYWRIGHT_BROWSERS_PATH=str(Path.home()/"Library/Caches/ms-playwright"))
   248      deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
   249      profile = tmp / "replay.sb"
   250      profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
   251                         '(allow network-bind network-inbound (local ip "localhost:*"))'
   252                         f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))'
   253                         f'(allow file-write* (subpath {json.dumps(str(tmp.resolve()))}) (literal "/dev/null"))')
   254      (tmp / "replay.json").write_text(json.dumps(spec))
   255      child = tmp / "replay.py"
   256      child.write_text(REPLAY)
   257      c = ctx.sh(["sandbox-exec", "-f", str(profile), str(python), str(child), str(ctx.path("03-pipelines"))],
   258                 cwd=tmp, env=env, timeout=1200, cache=False)
   259      if not c.ok:
   260          raise ValueError("independent offline video render failed")
   261      return tmp / "out"
   262  
   263  
   264  def recorded_phone(ctx, pack, man, rights):
   265      try:
   266          _, doc = _source(ctx, pack, man)
   267      except (ValueError, OSError, TypeError):
   268          return False
   269      consent = doc.get("consent_source")
   270      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   271              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   272              and rights.get("source") == "team member phone footage"
   273              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   274  
   275  
   276  def delivered_audio(ctx, src, pack, man, report, tmp):
   277      from cut import ingest, render
   278      tmp.mkdir(parents=True, exist_ok=True)
   279      edlpath = pack / "edl.json"
   280      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   281      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   282          raise ValueError("EDL missing or changed since the manifest")
   283      edl = ctx.json(edlpath, {}) or {}
   284      segments, at = edl.get("segments"), 0.
   285      if not isinstance(segments, list) or not segments:
   286          raise ValueError("no source cuts")
   287      for sg in segments:
   288          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   289          end = sg.get("audio_until", stop)
   290          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   291                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   292              raise ValueError("invalid source cut times")
   293          at = out_out
   294      ln = report.get("loudnorm") or {}
   295      tp = ln.get("target_tp")
   296      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   297          raise ValueError("invalid loudnorm targets")
   298      pr = checklib.probe(ctx, src)
   299      if not pr or not checklib.audio_stream(pr):
   300          raise ValueError("source has no decodable audio")
   301      audio = src
   302      if not ingest._video_ok(pr):
   303          audio = tmp / "ingest.m4a"
   304          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   305      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   306      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   307      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   308      render.loudnorm(cut, norm, tp=tp)
   309      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   310      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])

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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 65' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 311 465' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 466 602' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 18ms:
   311      same_audio(ctx, expected, final)
   312      return audio
   313  
   314  
   315  def owner(ctx, path):
   316      base = ctx.O
   317      if base not in path.parents:
   318          return None
   319      for pack in path.parents:
   320          if (pack / "manifest.json").is_file():
   321              return pack
   322          if pack == base:
   323              break
   324      return None
   325  
   326  
   327  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   328      from cut import run as cutrun
   329      from product import music
   330      parts, beds = [], {}
   331      for i, (path, pr) in enumerate(media):
   332          try:
   333              if not pr:
   334                  raise ValueError("media cannot be probed; absence of audio is unverified")
   335              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   336              if not streams:
   337                  continue
   338              if len(streams) != 1:
   339                  raise ValueError("additional audio streams have no verified provenance")
   340              pack = owner(ctx, path)
   341              if pack is None:
   342                  raise ValueError("audio has no owning manifest")
   343              man = ctx.json(pack / "manifest.json", {}) or {}
   344              work = tmp / f"shipped-{i}"
   345              work.mkdir()
   346              if pack in packs.values():
   347                  if pack not in replayed:
   348                      raise ValueError("source/final audio replay failed")
   349                  if path == pack / "final-9x16.mp4":
   350                      continue  # already checked by the source/EDL replay
   351                  if path.name == "proxy-480.mp4":
   352                      expected = work / "proxy.m4a"
   353                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   354                  elif path.name == "original-excerpts-360.mp4":
   355                      src = replayed[pack]
   356                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   357                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   358                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   359                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   360                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   361                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   362                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   363                  else:
   364                      raise ValueError("no independent audio replay for this cut output")
   365              elif man.get("pipeline") == "product":
   366                  scenes = pack / "scenes.json"
   367                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   368                             for e in man.get("outputs", []) if isinstance(e, dict)):
   369                      raise ValueError("product scenes are missing or changed")
   370                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   371                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   372                  if len(matches) != 1:
   373                      raise ValueError("audio is not identified by one product render")
   374                  fmt = matches[0]
   375                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   376                  if not _num(duration) or duration <= 0:
   377                      raise ValueError("invalid music duration")
   378                  if duration not in beds:
   379                      ctx.sha(music.__file__)
   380                      bed = tmp / f"bed-{len(beds)}.m4a"
   381                      music.build_bed(bed, duration, tmp / "music")
   382                      beds[duration] = bed
   383                  film = pack / fmt["render"]["output"]
   384                  if film.parent != pack:
   385                      raise ValueError("product film path is outside its pack")
   386                  expected = work / "film.mp4"
   387                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   388                  if path != film:
   389                      encoded = work / "proxy.m4a"
   390                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   391                      expected = encoded
   392              else:
   393                  raise ValueError("no independently replayable audio provenance")
   394              same_audio(ctx, expected, path)
   395              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   396          except Exception as exc:
   397              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   398          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   399      return parts
   400  
   401  
   402  def provenance_parts(ctx):
   403      from cut import provenance as prov
   404      vs = daylib.versions(ctx)
   405      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   406      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.O.rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   407      for p, pr in media:
   408          pack = owner(ctx, p)
   409          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   410              packs[ctx.rel(pack)] = pack
   411      parts, tmp = [], checklib.tempdir("hg6-prov-")
   412      try:
   413          meas, recs, replayed = {}, {}, {}
   414          for v, pack in packs.items():
   415              man = ctx.json(pack / "manifest.json", {}) or {}
   416              try:
   417                  src, doc = _source(ctx, pack, man)
   418                  raw, key = src.parent, str(src)
   419                  if key not in meas:
   420                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   421                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   422                      raise ValueError("measurement differs from verified source footage")
   423                  recs[v] = (meas[key], doc, raw, man)
   424              except Exception as exc:  # a failed measurement never clears provenance
   425                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   426          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   427                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   428                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   429          controls = []
   430          for m, doc, raw, _ in recs.values():
   431              if "error" in m or not doc.get("audio_master"):
   432                  continue
   433              try:
   434                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   435                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   436                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   437                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   438              except Exception as exc:  # noqa: BLE001
   439                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   440          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   441                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   442          for v, pack in packs.items():
   443              r = recs.get(v)
   444              rj = ctx.json(pack / "render.json", {}) or {}
   445              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   446              if not r or "error" in r[0]:
   447                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   448                  continue
   449              m, doc, raw, man = r
   450              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   451                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   452              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   453                      and rec.get("source_file") == m.get("source_file") and corr
   454                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   455              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   456                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   457              try:
   458                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   459                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   460              except Exception as exc:
   461                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   462              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   463              rights = ctx.json(pack / "rights.json", {}) or {}
   464              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   465              says_synth = bool(TTS.search(NEG.sub("", decl)))

 succeeded in 21ms:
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

 succeeded in 22ms:
   466              if m.get("voice") == "synthetic":
   467                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   468                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   469              else:
   470                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   471                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   472              if man.get("postable") is not False:
   473                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   474              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   475          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   476      finally:
   477          checklib.rmtree(tmp)
   478      return parts
   479  
   480  
   481  def generated(ctx):
   482      base = ctx.path("assets/generated")
   483      candidates = {p.parent for p in base.rglob("*") if p.is_file() and
   484                    (p.suffix.lower() in VIDEO or p.name in ("job.json", "intent.json", "weekly-cap.json"))}
   485      for p in ctx.path("assets").rglob("manifest.json"):
   486          man = ctx.json(p, {}) or {}
   487          if man.get("ai_generated") is True or man.get("higgsfield"):
   488              candidates.add(p.parent)
   489      result = []
   490      for g in sorted(candidates):
   491          clips = generation_videos(g)
   492          man = ctx.json(g / "manifest.json", {}) or {}
   493          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   494              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   495          staged = bool(clips) and not marked
   496          for clip in clips if staged else []:
   497              verified = False
   498              for pack in clip.parents:
   499                  if pack != base and base not in pack.parents:
   500                      break
   501                  try:
   502                      man = ctx.json(pack / "manifest.json", {}) or {}
   503                      if pack == g and (g / "source.json").is_file():
   504                          man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
   505                      src, doc = _source(ctx, pack, man)
   506                      verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   507                                and ctx.sha(src) == ctx.sha(clip)
   508                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   509                  except (ValueError, OSError, TypeError):
   510                      continue
   511                  if verified:
   512                      break
   513              staged = staged and verified
   514          if not staged:
   515              result.append(g)
   516      return result
   517  
   518  
   519  def generation_videos(g):
   520      return sorted(p for p in g.iterdir() if p.is_file() and p.suffix.lower() in VIDEO)
   521  
   522  
   523  def replay_proxy(ctx, src, dst, pipeline):
   524      if pipeline == "cut":
   525          for vb in (650, 480, 340):
   526              _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   527                        "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   528                        "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", dst])
   529              if dst.stat().st_size <= 4_000_000:
   530                  return
   531          raise ValueError("replayed cut proxy exceeds its size limit")
   532      _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
   533                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart", dst])
   534  
   535  
   536  def visual_parts(ctx, tmp):
   537      tmp.mkdir(parents=True, exist_ok=True)
   538      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   539      counts = {k: 0 for k in bad}
   540  
   541      def frames(group, src, times, questions):
   542          counts[group] += 1
   543          ctx.sha(src)
   544          for t in times:
   545              ref = f"hg6-frame-{len(jobs)}"
   546              png = tmp / f"{ref}.png"
   547              if _grab(ctx, src, t, png):
   548                  jobs.append((group, ref, png, questions))
   549              else:
   550                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   551  
   552      for g in generated(ctx):
   553          for clip in generation_videos(g) or [g / "clip.mp4"]:
   554              pr = checklib.probe(ctx, clip) or {}
   555              dur = float((pr.get("format") or {}).get("duration") or 0)
   556              streams = [s.get("codec_type") for s in pr.get("streams", [])]
   557              if streams != ["video"]:
   558                  bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   559              if not _num(dur) or dur <= 0:
   560                  bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   561              else:
   562                  frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   563      for v in daylib.versions(ctx):
   564          q = {k: Q[k] for k in ("genperson", "genui")}
   565          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   566          pr = checklib.probe(ctx, final) or {}
   567          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   568              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   569              continue
   570          dur = float((pr.get("format") or {}).get("duration") or 0)
   571          if not _num(dur) or dur <= 0:
   572              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   573              continue
   574          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   575      base = ctx.O
   576      for p in sorted(base.rglob("*")):
   577          if p.is_symlink() and p.is_dir():
   578              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   579          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   580              continue
   581          pr = checklib.probe(ctx, p) or {}
   582          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   583          if len(streams) != 1:
   584              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   585              continue
   586          vs = streams[0]
   587          duration = float((pr.get("format") or {}).get("duration") or 0)
   588          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   589          if animated and (not _num(duration) or duration <= 0):
   590              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   591              continue
   592          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   593          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   594      with ThreadPoolExecutor(max_workers=6) as ex:
   595          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   596      for (group, ref, _, questions), ans in answers:
   597          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   598              bad[group].append(f"{ref}: flagged or missing Jev answer")
   599      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   600               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   601  
   602  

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
/bin/zsh -lc 'wc -l 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     346 03-pipelines/verify/ctx.py
     480 03-pipelines/verify/checklib.py
     190 03-pipelines/verify/daylib.py
     389 03-pipelines/verify/runner.py
     578 03-pipelines/verify/codegate.py
     119 03-pipelines/cut/provenance.py
    2102 total

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 741 815' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 603 740' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
   741                  prove(film)
   742                  expected = work / f"proxy-{len(verified)}.mp4"
   743                  replay_proxy(ctx, film, expected, pipeline)
   744              else:
   745                  if pack not in renders:
   746                      renders[pack] = None
   747                      renders[pack] = native_replay(ctx, pack, man, lineage.get(pack, set()), work / f"render-{len(renders)}")
   748                  if renders[pack] is None:
   749                      raise ValueError("independent video replay failed for this pack")
   750                  expected = renders[pack] / path.relative_to(pack)
   751              if digest(expected) != digest(path):
   752                  raise ValueError("shipped video differs from independent edit/render replay")
   753          pending.remove(path)
   754          verified.add(path)
   755  
   756      try:
   757          for path in sorted(ctx.O.rglob("*")):
   758              if path.is_file() and path.suffix.lower() in VIDEO:
   759                  try:
   760                      prove(path)
   761                  except Exception as exc:
   762                      bad.append(f"{ctx.rel(path)}: {type(exc).__name__}: {str(exc)[:160]}")
   763      finally:
   764          checklib.rmtree(work)
   765      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   766              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   767  
   768  
   769  def run(ctx):
   770      parts = []
   771      man = ctx.json(f"{B}/manifest.json", {}) or {}
   772      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   773      job = ctx.json(f"{B}/job.json", {}) or {}
   774      intent = ctx.json(f"{B}/intent.json", {}) or {}
   775      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   776      clip_sha = ctx.sha(f"{B}/clip.mp4")
   777      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   778      frames = jf.get("frames", [])
   779      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   780      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   781      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   782                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   783      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   784      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   785      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   786      h = (man.get("higgsfield") or [{}])[0]
   787      prompt = (job.get("params") or {}).get("prompt", "")
   788      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   789                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   790                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   791                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   792      tmp = checklib.tempdir("hg6-")
   793      try:
   794          parts.extend(visual_parts(ctx, tmp))
   795          parts.append(job_part(ctx, generated(ctx)))
   796      finally:
   797          checklib.rmtree(tmp)
   798      voice = []
   799      for v in daylib.versions(ctx):
   800          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   801          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   802          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   803          synth = bool(TTS.search(NEG.sub("", decl)))
   804          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   805              voice.append(f"{v}: synthetic voice not declared or postable")
   806          if m.get("postable") is not False:
   807              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   808              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   809                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   810      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   811      parts.extend(provenance_parts(ctx))
   812      for v in daylib.versions(ctx):
   813          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   814          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   815      return ctx.all_of(parts)

 succeeded in 31ms:
   603  def job_part(ctx, gens):
   604      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   605      lineage, decoded, by_video, clips = {}, {}, None, {}
   606  
   607      def digest(path):
   608          sha = ctx.sha(path)
   609          if not sha:
   610              raise ValueError("video lineage source is missing")
   611          if sha not in decoded:
   612              decoded[sha] = video_digest(ctx, path)
   613          return decoded[sha]
   614  
   615      for g in gens:
   616          job = ctx.json(g / "job.json", {}) or {}
   617          jid = job.get("id")
   618          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   619              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   620          else:
   621              by_id[jid] = (g, job)
   622          intent = ctx.json(g / "intent.json", {}) or {}
   623          videos = generation_videos(g)
   624          clips[g] = next((p for p in videos if ctx.sha(p) == intent.get("clip_sha256")), g / "clip.mp4")
   625          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(clips[g])
   626          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   627                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256")
   628                and all(contained(ctx, p) and ctx.sha(p) == sha for p in videos))
   629          cap = ctx.json(g / "weekly-cap.json", None)
   630          if cap is not None:
   631              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   632          if not ok:
   633              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   634          if sha:
   635              by_sha.setdefault(sha, set()).add(jid)
   636          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   637          if isinstance(asset, str) and asset:
   638              if asset in by_asset:
   639                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   640              by_asset[asset] = jid
   641      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   642      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   643      for p in manifests:
   644          man = ctx.json(p, {}) or {}
   645          refs = set()
   646          for h in man.get("higgsfield") or []:
   647              n += 1
   648              shipped += p in output_manifests
   649              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   650              if not found:
   651                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   652                  continue
   653              refs.add(h["job_id"])
   654              g, job = found
   655              intent = ctx.json(g / "intent.json", {}) or {}
   656              prompt, credits = h.get("prompt"), h.get("credits")
   657              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   658                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   659              if not ok:
   660                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   661          if p not in output_manifests:
   662              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   663                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   664              continue
   665          used, sources = set(), set()
   666          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   667              if not isinstance(e, dict):
   668                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   669                  continue
   670              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   671              if e.get("asset_id") in by_asset:
   672                  entry_jobs.add(by_asset[e["asset_id"]])
   673              name = e.get("path") or e.get("file")
   674              if isinstance(name, str) and name:
   675                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   676                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   677                  for g in gens:
   678                      if src.resolve() == clips[g].resolve():
   679                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   680                  if src.suffix.lower() in VIDEO or entry_jobs:
   681                      if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   682                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
   683                      elif not entry_jobs:
   684                          try:
   685                              recorded, _ = _source(ctx, p.parent, man)
   686                              if recorded != src.resolve():
   687                                  raise ValueError("video input is not the verified source footage")
   688                              sources.add(recorded)
   689                          except (ValueError, OSError, TypeError):
   690                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   691              if any(j in by_id and e.get("sha256") != ctx.sha(clips[by_id[j][0]]) for j in entry_jobs):
   692                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   693              for j in entry_jobs:
   694                  if j in by_id and contained(ctx, clips[by_id[j][0]]) and e.get("sha256") == ctx.sha(clips[by_id[j][0]]):
   695                      sources.add(clips[by_id[j][0]].resolve())
   696              used.update(entry_jobs)
   697          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   698          used.update(rights.get("job_ids") or [])
   699          if not used <= refs:
   700              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   701          lineage[p.parent] = sources
   702      work = checklib.tempdir("hg6-video-")
   703      verified, renders, pending = set(), {}, set()
   704  
   705      def prove(path):
   706          nonlocal by_video
   707          if path in verified:
   708              return
   709          if path in pending:
   710              raise ValueError("cyclic video provenance")
   711          pending.add(path)
   712          sha, pack = ctx.sha(path), owner(ctx, path)
   713          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   714          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   715                     and (pack / e["path"]).resolve() == path.resolve()]
   716          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha:
   717              raise ValueError("shipped video lacks a contained, uniquely hashed output")
   718          jobs, derived = by_sha.get(sha, set()), False
   719          if not jobs:
   720              if by_video is None:
   721                  by_video = {}
   722                  for g in gens:
   723                      by_video.setdefault(digest(clips[g]), set()).update(by_sha.get(ctx.sha(clips[g]), set()))
   724              jobs = by_video.get(digest(path), set())
   725          derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src) for src in lineage.get(pack, set()))
   726          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   727          if not jobs <= refs:
   728              raise ValueError("shipped generated clip has no owning job reference")
   729          if not derived:
   730              pipeline, film = man.get("pipeline"), None
   731              if pipeline == "cut" and path == pack / "proxy-480.mp4":
   732                  film = pack / "final-9x16.mp4"
   733              elif pipeline == "product":
   734                  scenes = bound_doc(ctx, pack, man, "scenes.json")
   735                  matches = [f for f in scenes["formats"].values() if path.name == f.get("render", {}).get("proxy", {}).get("file")]
   736                  if len(matches) == 1:
   737                      film = pack / matches[0]["render"]["output"]
   738                      if film.parent != pack or path.parent != pack:
   739                          raise ValueError("product proxy/film is outside its pack")
   740              if film:

 succeeded in 45ms:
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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def |HG6|hg6|tempfile|jev|probe|subprocess'"' 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 08-audit 03-pipelines 03-pipelines/cut/tests 03-pipelines/product/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

03-pipelines/cut/tests:
__init__.py
__pycache__
test_assemble.py
test_core.py
test_provenance.py
test_recipes.py
test_review_fixes.py
test_zab68_end_question.py
test_zab68_privacy.py

03-pipelines/product/tests:
__init__.py
__pycache__
test_claimcheck.py
test_gates.py
test_product.py

08-audit:
acceptance-01
acceptance-02
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

 succeeded in 147ms:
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

 succeeded in 179ms:
03-pipelines/verify/checklib.py:3:The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
03-pipelines/verify/checklib.py:12:import tempfile
03-pipelines/verify/checklib.py:23:def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:49:    """ffprobe the file ourselves (not the pipeline's report)."""
03-pipelines/verify/checklib.py:54:    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
03-pipelines/verify/checklib.py:63:def video_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:67:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:71:def fps(stream: dict) -> float | None:
03-pipelines/verify/checklib.py:79:def loudness(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:96:def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
03-pipelines/verify/checklib.py:110:def median(xs):
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:115:    return Path(tempfile.mkdtemp(prefix=prefix))
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:127:def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
03-pipelines/verify/checklib.py:133:def count_words(s: str) -> int:
03-pipelines/verify/checklib.py:137:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):
03-pipelines/verify/checklib.py:185:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:189:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:213:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:214:    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
03-pipelines/verify/checklib.py:216:    import subprocess
03-pipelines/verify/checklib.py:224:        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
03-pipelines/verify/checklib.py:229:    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
03-pipelines/verify/checklib.py:233:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:264:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:272:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:282:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:290:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:326:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:339:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:416:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:94:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:105:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:154:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:162:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:188:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:210:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:227:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:272:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:294:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:308:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,

 succeeded in 186ms:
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

codex
HG6 adds fresh frame scans and audio/video replay to the recorded reports. I’m checking the coverage boundaries and whether the replay can reject valid media or accept unverified provenance.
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
/bin/zsh -lc 'ls 08-audit/gate-tests 08-audit/verify 07-outputs/acceptance-01 assets/generated' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01:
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

08-audit/verify:
astra
run.lock

assets/generated:
broll-01
motion-stage
p05-daily-v1
p05-motion-stage
p05-safe-zone-proof
p05-safe-zone-proof.mp4
p05-tmp-snap

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 48 132' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 03-pipelines/cut/tests/*.py 03-pipelines/product/tests/*.py 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def |read|write|subprocess|font|asset|ZS_'"' 03-pipelines/cut/render.py 03-pipelines/product/render.py 03-pipelines/product/music.py 03-pipelines/cut/ingest.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 213 232' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 111ms:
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

 succeeded in 151ms:
03-pipelines/cut/render.py:13:import subprocess
03-pipelines/cut/render.py:34:def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:42:    # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
03-pipelines/cut/render.py:47:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:69:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:93:def measure_loudness(path: Path) -> dict:
03-pipelines/cut/render.py:109:# What the extra blocks say. The QC reads every pixel from y 850 down as caption (qc/checks.py, _pixels_by_zone), so a block
03-pipelines/cut/render.py:117:def line_span(edl: dict, ln: str):
03-pipelines/cut/render.py:122:def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
03-pipelines/cut/render.py:168:def block_record(plan: dict, project: Path) -> dict:
03-pipelines/cut/render.py:169:    """What the render mounted: per block, its template, the composition file as built (sha256 of the bytes HyperFrames read)
03-pipelines/cut/render.py:194:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
03-pipelines/cut/render.py:195:    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
03-pipelines/cut/render.py:198:    cm.jwrite(plan_path, plan)
03-pipelines/cut/render.py:202:               "--with", "fonttools", "--with", "brotli", "python", str(build), "build", "--plan", str(plan_path),
03-pipelines/cut/render.py:209:    html = idx.read_text(encoding="utf-8")
03-pipelines/cut/render.py:212:    comp.write_text(patch_block(comp.read_text(encoding="utf-8")), encoding="utf-8")
03-pipelines/cut/render.py:213:    cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
03-pipelines/cut/render.py:221:        raise cm.CutError("daily-v1 index.html already holds a footage layer")
03-pipelines/cut/render.py:223:    idx.write_text(html, encoding="utf-8")
03-pipelines/cut/render.py:227:def trim_chunk_ends(html_text: str) -> str:
03-pipelines/cut/render.py:256:def patch_block(html_text: str) -> str:
03-pipelines/cut/render.py:270:def chunk_schedule(cues: list[dict]) -> list[dict]:
03-pipelines/cut/render.py:295:def schedule_from_html(html_text: str) -> list[dict]:
03-pipelines/cut/render.py:305:def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
03-pipelines/cut/render.py:315:def mux(video: Path, audio: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:321:def decode_ok(path: Path) -> None:
03-pipelines/cut/render.py:331:def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
03-pipelines/cut/render.py:338:def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
03-pipelines/cut/render.py:368:def make_audio_tp(edl, src_audio, workdir, tp):
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/render.py:385:def make_cover(final: Path, dst: Path, at: float) -> Path:
03-pipelines/cut/render.py:390:def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
03-pipelines/product/render.py:16:from _lib.atomic import atomic_write_json
03-pipelines/product/render.py:23:WORK_REL = "assets/product-work"
03-pipelines/product/render.py:36:def work_dir() -> Path:
03-pipelines/product/render.py:40:def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
03-pipelines/product/render.py:45:    (proj / "assets").mkdir(parents=True)
03-pipelines/product/render.py:46:    (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
03-pipelines/product/render.py:48:        shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
03-pipelines/product/render.py:49:    (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
03-pipelines/product/render.py:50:    (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
03-pipelines/product/render.py:52:        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
03-pipelines/product/render.py:53:    (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
03-pipelines/product/render.py:57:def frame_count(path: Path) -> int:
03-pipelines/product/render.py:58:    p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
03-pipelines/product/render.py:66:def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
03-pipelines/product/render.py:75:    proj = write_project(spec, aspect, h[:12], brand)
03-pipelines/product/render.py:92:def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
03-pipelines/product/render.py:96:    lst.write_text("".join(f"file '{s}'\n" for s in segs))
03-pipelines/product/render.py:117:def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False,
03-pipelines/product/music.py:31:def hz(root: float, semis: float) -> float:
03-pipelines/product/music.py:35:def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
03-pipelines/product/music.py:77:def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
03-pipelines/product/music.py:96:def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
03-pipelines/product/music.py:108:def write_wav(path: Path, duration_s: float) -> Path:
03-pipelines/product/music.py:121:        w.writeframes(bytes(frames))
03-pipelines/product/music.py:125:def measure(path: Path) -> dict:
03-pipelines/product/music.py:134:def normalise_encode(wav: Path, dest: Path) -> dict:
03-pipelines/product/music.py:147:def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
03-pipelines/product/music.py:151:    write_wav(wav, duration_s)
03-pipelines/cut/ingest.py:1:"""Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.
03-pipelines/cut/ingest.py:4:byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
03-pipelines/cut/ingest.py:21:def _video_ok(info: dict) -> bool:
03-pipelines/cut/ingest.py:35:def hdr_reason(info: dict) -> str | None:
03-pipelines/cut/ingest.py:52:def ingest(day, work: Path, root: Path | None = None) -> dict:
03-pipelines/cut/ingest.py:54:    src_doc = json.loads((raw / "source.json").read_text())
03-pipelines/cut/ingest.py:80:    atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
03-pipelines/cut/ingest.py:84:def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
03-pipelines/cut/ingest.py:103:    if (raw / "source.json").exists() and json.loads((raw / "source.json").read_text()).get("kind") == "internal_rehearsal":
03-pipelines/cut/ingest.py:106:           "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
03-pipelines/cut/ingest.py:112:    atomic.atomic_write_json(raw / "source.json", doc)

 succeeded in 157ms:
03-pipelines/cut/tests/test_provenance.py:1:"""Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""

 succeeded in 122ms:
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

 succeeded in 215ms:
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
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__pycache__
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a3_versions_and_rights.py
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
test_c1_observation_store_discovery.py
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
test_c4_markers_and_inline_text.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_captured_scene_text.py
test_d1_logos_and_vtt.py
test_d1_scan_budget.py
test_d1_sol_findings.py
test_d1_watermark_context.py
test_d2_audio_coverage.py
test_d2_colour_and_silence.py
test_d2_sol_findings.py
test_d2_source_alignment_and_glyphs.py
test_d2_source_motion_and_aac.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_dim_glyphs_and_hook_roles.py
test_d3_frame_scan_budget.py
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
test_d5_native_loudness.py
test_d5_render_encoder.py
test_d5_sol_regressions.py
test_d5_source_audio_selection.py
test_d6_acceptance.py
test_d6_complete_source_takes.py
test_d6_social_captions_and_frame_names.py
test_d6_timed_truth_and_promises.py
test_d7_acceptance.py
test_d7_brand_eases_and_ambient.py
test_d7_fps_authorities.py
test_d7_motion_resolution.py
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
test_e3_subtitle_layout_and_tier_prices.py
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
test_hg1_executable_bindings.py
test_hg1_keyword_alias_host_numeric.py
test_hg1_reflection_mutations_async.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_python_sensitive_values.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_child_windows_and_destinations.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_run_binding_and_sinks.py
test_hg4_scope_payload_interpreters_timing.py
test_hg4_sol_findings.py
test_hg4_static_proof_budget.py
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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 305 399' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/ingest.py 1 83' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|broll|generated|voice|phone|replay' 01-plan/SPEC.md 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 1 110' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/tests/test_provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 30ms:
   305  def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
   306      if out.exists():
   307          out.unlink()
   308      r = cm.sh(["npx", "--yes", cm.HF, "render", str(project), "-o", str(out), "-q", "standard", "--video-bitrate", "9M",
   309                 "--max-bitrate", "12M", "--quiet"], timeout=timeout)
   310      if r.returncode != 0 or not out.is_file():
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
   384  
   385  def make_cover(final: Path, dst: Path, at: float) -> Path:
   386      cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
   387      return dst
   388  
   389  
   390  def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
   391      vf = ["setsar=1"] + ([f"scale={scale}"] if scale else [])
   392      cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
   393      return dst

 succeeded in 18ms:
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

 succeeded in 31ms:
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

 succeeded in 41ms:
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
    35      parts, labels = [], []
    36      for i, sg in enumerate(edl["segments"]):
    37          z = sg["zoom"]
    38          crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
    39          parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
    40                       f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
    41          labels.append(f"[v{i}]")
    42      # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    43      push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
    44              f"crop={cm.W}:{cm.H},setsar=1")
    45      parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    46      script = dst.with_suffix(".filter.txt")
    47      script.write_text(";\n".join(parts), encoding="utf-8")
    48      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
    49                 "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    50      script.unlink(missing_ok=True)
    51      return dst
    52  
    53  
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
    93  def measure_loudness(path: Path) -> dict:
    94      """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    95      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    96                timeout=600)
    97      err = r.stderr or ""
    98      tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    99      mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
   100      mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
   101      lra = re.search(r"LRA:\s+([\d.]+) LU", tail)
   102      if not mi:
   103          raise cm.CutError("ebur128 gave no loudness")
   104      return {"integrated_lufs": float(mi.group(1)), "true_peak_dbtp": float(mp.group(1)) if mp else None,
   105              "lra_lu": float(lra.group(1)) if lra else None}
   106  
   107  
   108  # ---- HyperFrames project ---------------------------------------------------------------------
   109  # What the extra blocks say. The QC reads every pixel from y 850 down as caption (qc/checks.py, _pixels_by_zone), so a block
   110  # that draws below y 850 is measured as caption text. The timeline and checklist rows start at y 480 and 500 with 150 px

 succeeded in 101ms:
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:50:| Where the examples live | `07-outputs/_examples/` | `07-outputs/acceptance-01/` | `07-outputs/acceptance-01/` (O). Audit evidence in `08-audit/acceptance-01/` (A). Nightly checks write `08-audit/verify/<date>/`. | One named run makes the evidence atomic and replayable. |
01-plan/SPEC.md:68:Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:
01-plan/SPEC.md:70:- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
01-plan/SPEC.md:93:1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
01-plan/SPEC.md:129:| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
01-plan/SPEC.md:130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | MausBot owns the loop: jobs, handoffs, schedules, owner interaction (`09-mausbot/WORKFLOW.md`). The engine is the toolbox it calls. Posting, sending and spending stay behind the Slack approval gate; "Sending on your behalf" stays off. |
01-plan/SPEC.md:140:phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A ca
01-plan/SPEC.md:236:Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
01-plan/SPEC.md:240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:313:Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after 
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:369:**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
01-plan/SPEC.md:371:**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as v
01-plan/SPEC.md:377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal
01-plan/SPEC.md:429:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat
01-plan/SPEC.md:439:3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
01-plan/SPEC.md:440:4. No generated product UI.
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
01-plan/SPEC.md:472:| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
01-plan/SPEC.md:489:$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
01-plan/SPEC.md:494:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
08-audit/gate-tests/fixes/test_a3_directory_symlinks.py:26:        "higgsfield": [], "ai_generated": False,
08-audit/gate-tests/fixes/test_a3_versions_and_rights.py:21:        "tools": {"python": "3.13"}, "higgsfield": [], "ai_generated": True,
08-audit/gate-tests/fixes/test_a3_versions_and_rights.py:69:                    models=[], ai_generated=False, prompt_versions=value)), [])
08-audit/gate-tests/fixes/test_a4_acceptance.py:36:        for name, rel in (("asset-alpha", "assets/audio/clip.wav"), ("asset-beta", "assets/generated/card.webp")):
08-audit/gate-tests/fixes/test_a4_acceptance.py:81:                    "assets/generated/scene.json", "assets/stills/no-extension"):
08-audit/gate-tests/fixes/test_a4_acceptance.py:95:                    "07-outputs/week-02/phone.3gp"):
08-audit/gate-tests/fixes/test_c1_ellipsis_and_planted_outcomes.py:141:    def test_all_generated_ellipsis_candidates_are_normalized(self):
08-audit/gate-tests/fixes/test_c2_human_note_placeholders.py:22:    "The wide camera was not available so we filmed on the phone.",
08-audit/gate-tests/fixes/test_c2_sol_findings.py:107:                "They must not use a cloned voice.", "Alex does not film Laura.",
08-audit/gate-tests/fixes/test_c2_sol_findings.py:139:                "I will not use an AI avatar. Use a cloned voice.",
08-audit/gate-tests/fixes/test_c2_spoken_and_cuts.py:66:                                 (7, ("AI avatars", "AI-generated people", "digital humans", "cloned voice",
08-audit/gate-tests/fixes/test_c2_spoken_and_cuts.py:67:                                      "voice clones", "synthetic hosts", "virtual presenters"))):
08-audit/gate-tests/fixes/test_c2_stakes_and_prohibitions.py:102:                "Do not use an AI avatar for the presenter. Use a cloned voice.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:79:                "No cloned voice may be used for narration.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:94:                "Do not use an AI avatar as the presenter. Use a cloned voice.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:110:                "Avoid AI-generated people.", "Exclude Alex’s studio.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:112:                "AI avatars are forbidden.", "No cloned voice may be used.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:114:                "No AI avatars or AI-generated people.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:115:                "Do not use an AI avatar or a cloned voice.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:125:            "No AI avatar may appear. Use a cloned voice.",
08-audit/gate-tests/fixes/test_c2_visible_text_and_evidence.py:134:            "No AI avatar in a shot showing a cloned voice presenter.",
08-audit/gate-tests/fixes/test_d1_watermark_context.py:1:"""Watermark attribution and caption-context controls; all generated files are temporary."""
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:37:            voice_end = audio_end - offset - silent_tail
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:38:            expr = f"if(between(t,1,1.2)+gte(t,{voice_end}),0,0.25*sin(2*PI*440*t))"
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:64:        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:79:        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:90:        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
08-audit/gate-tests/fixes/test_d2_audio_coverage.py:103:        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
08-audit/gate-tests/fixes/test_d2_sol_findings.py:292:            voice = array("h", [4000, -4000]) * 8000
08-audit/gate-tests/fixes/test_d2_sol_findings.py:293:            samples = array("h", [0]) * round(lead * 16000) + voice
08-audit/gate-tests/fixes/test_d2_sol_findings.py:294:            samples += array("h", [0]) * round(inner * 16000) + voice
08-audit/gate-tests/fixes/test_d2_source_motion_and_aac.py:1:"""D2 source motion and codec controls; all generated media stays in temporary folders."""
08-audit/gate-tests/fixes/test_d2_tail_source_contract.py:35:        voice = array("h", [4000, -4000]) * 8000
08-audit/gate-tests/fixes/test_d2_tail_source_contract.py:36:        samples = voice + array("h", [0]) * 3200 + voice + array("h", [0]) * round(tail * 16000)
08-audit/gate-tests/fixes/test_d3_acceptance.py:119:    def test_webvtt_voice_classes_entities_and_adjacent_spans_match_visible_text(self):
08-audit/gate-tests/fixes/test_d5_acceptance.py:107:    def test_final_with_honest_input_statistics_still_needs_replay_match(self):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:1:"""D5 replay comparisons must account for measured AAC loss; fixtures stay in temp."""
08-audit/gate-tests/fixes/test_d5_codec_loss.py:41:    def test_valid_noisy_two_pass_aac_accepts_identical_and_bitrate_replays(self):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:65:        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:68:    def test_noisy_mp4_matches_hashed_source_and_edl_replay(self):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:92:    def test_unencoded_normalized_audio_is_not_an_encoded_replay(self):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:93:        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
08-audit/gate-tests/fixes/test_d5_codec_loss.py:104:        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
08-audit/gate-tests/fixes/test_d5_decode_and_encoder.py:1:"""D5 rejects recoverable AAC corruption and replays the producer's encoder target."""
08-audit/gate-tests/fixes/test_d5_decode_and_encoder.py:79:    def test_valid_pink_noise_replays_at_the_producer_target(self):
08-audit/gate-tests/fixes/test_d5_render_encoder.py:1:"""D5 replays hash-bound encoder targets without relaxing its audio comparison."""
08-audit/gate-tests/fixes/test_d5_render_encoder.py:81:        self.assertIn("differs from the independently replayed", detail)
08-audit/gate-tests/fixes/test_d5_render_encoder.py:106:        self.assertIn("differs from the independently replayed", detail)
08-audit/gate-tests/fixes/test_d5_render_encoder.py:113:    def test_legacy_192k_producer_report_still_replays(self):
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:78:    def replay_ok(self):
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:83:             patch.object(d5, "two_pass_part", return_value=("replay isolated", True, "")), \
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:101:        self.assertFalse(self.replay_ok())
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:111:        self.assertFalse(self.replay_ok())
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:118:        self.assertFalse(self.replay_ok())
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:120:    def test_gain_change_within_loudness_limits_still_fails_replay(self):
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:125:        self.assertFalse(self.replay_ok())
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:127:    def test_truncated_audio_fails_replay(self):
08-audit/gate-tests/fixes/test_d5_sol_regressions.py:131:        self.assertFalse(self.replay_ok())
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:1:"""D5 replays ingest's selected source audio; all media stays in temp."""
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:83:    def test_native_source_replays_default_second_track(self):
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:88:    def test_converted_source_replays_default_second_track(self):
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:93:    def test_native_source_replays_widest_second_track_without_default(self):
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:98:    def test_converted_source_replays_widest_second_track_without_default(self):
08-audit/gate-tests/fixes/test_d5_source_audio_selection.py:110:    def test_extra_final_track_still_fails_measurement_and_replay(self):
08-audit/gate-tests/fixes/test_d6_acceptance.py:279:    def test_seeded_replay_uses_numeric_latest_and_only_scratch_writes(self):
08-audit/gate-tests/fixes/test_d6_acceptance.py:320:    def test_negation_replay_plants_known_scratch_speech_without_real_negations(self):
08-audit/gate-tests/fixes/test_d6_acceptance.py:356:                exec(compile(argv[3], "<seeded-replay>", "exec"), {})
08-audit/gate-tests/fixes/test_d7_motion_syntax.py:90:    def test_css_generated_label_cannot_gain_ambient_exemption(self):
08-audit/gate-tests/fixes/test_d8_acceptance.py:52:        text += 'IG TikTok restore the word at 00:12 replay 2 s either side'
08-audit/gate-tests/fixes/test_d8_acceptance.py:54:        text += '<script>function replayCut(){} replayCut();' + executable + '</script>'
08-audit/gate-tests/fixes/test_d8_acceptance.py:81:    def test_expected_labels_and_noop_replay_cannot_pass(self):
08-audit/gate-tests/fixes/test_d8_acceptance.py:128:            replay=dict(files_in_out_dir=['final-9x16.mp4'],partials_left=[],decodes=True),edl_replay=dict(identical_edl=True,model_calls=0))))
08-audit/gate-tests/fixes/test_d8_acceptance.py:146:        (module / "render.py").write_text('def render_final(*a):\n    print(\'{"ok":true,"replay":{"decodes":true}}\')\n')
08-audit/gate-tests/fixes/test_d8_acceptance.py:200:        data = dict(day=1, day2='01', version=1, title='Fixture', lede='Fixture', internal=False, ai_generated=False,
08-audit/gate-tests/fixes/test_d8_indirect_and_masks.py:163:        self.assertIn("replay exit 1", part[2])
08-audit/gate-tests/fixes/test_d8_media_bindings.py:62:    def test_replay_rejects_unrelated_local_media_binding(self):
08-audit/gate-tests/fixes/test_d8_media_bindings.py:67:        self.assertFalse(self.probe_fixture(expected)["checks"]["replay"])
08-audit/gate-tests/fixes/test_d8_media_bindings.py:187:                            str(self.pack / "final-9x16.mp4"), "-c", "copy", "-metadata", "comment=replayed",
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:16:fixtures = load("d8_replay_fixtures", "test_d8_acceptance.py")
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:27:    def replay(self, script=""):
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:31:        return self.probe_fixture(expected)["checks"]["replay"]
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:34:        self.assertTrue(self.replay())
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:37:        self.assertFalse(self.replay("vO.addEventListener('play',()=>vO.pause())"))
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:40:        self.assertFalse(self.replay("vO.addEventListener('play',()=>{if(vC.currentTime<4)vO.pause()})"))
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:43:        self.assertFalse(self.replay("vC.addEventListener('timeupdate',()=>{if(vC.currentTime>=4)vO.pause()})"))
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:46:        self.assertFalse(self.replay("vO.playbackRate=4"))
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:50:    def replay(self, before=True, after=True, rate=1):
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:76:                raise AssertionError("replay rejected")
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:78:        node = next(n for n in ast.walk(ast.parse(d8.BROWSER)) if isinstance(n, ast.FunctionDef) and n.name == "replay")
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:79:        exec(compile(ast.Module(body=[node], type_ignores=[]), "D8 replay", "exec"), scope)
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:80:        scope["replay"]()
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:83:        self.replay()
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:87:            self.replay(before=False, after=False)
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:92:                self.replay(before=before, after=after)
08-audit/gate-tests/fixes/test_d8_replay_stationary_imports.py:96:            self.replay(rate=4)
08-audit/gate-tests/fixes/test_d8_sol_findings.py:67:        with patch.object(d8, "script_network", return_value=[]), patch.object(d8, "browser_probe", return_value={"checks": {"replay": True}}):
08-audit/gate-tests/fixes/test_d8_sol_findings.py:124:        self.assertFalse(self.probe_fixture(expected)["checks"]["replay"])
08-audit/gate-tests/fixes/test_d8_sol_findings.py:129:        self.assertTrue(self.probe_fixture(expected)["checks"]["replay"])
08-audit/gate-tests/fixes/test_e1_sol_timeline.py:128:    def test_replayed_note_cannot_satisfy_the_new_note(self):
08-audit/gate-tests/fixes/test_e3_rendered_claims.py:21:    def test_css_generated_price_name_and_provenance_are_scanned(self):
08-audit/gate-tests/fixes/test_e3_rendered_claims.py:81:    def test_local_stylesheet_generated_content_is_loaded_and_hashed(self):
08-audit/gate-tests/fixes/test_e4_acceptance.py:52:        self.broll = self.root / e4.B
08-audit/gate-tests/fixes/test_e4_acceptance.py:53:        self.broll.mkdir(parents=True)
08-audit/gate-tests/fixes/test_e4_acceptance.py:54:        shutil.copyfile(self.source / "clip.mp4", self.broll / "clip.mp4")
08-audit/gate-tests/fixes/test_e4_acceptance.py:57:        self.write(self.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.h],
08-audit/gate-tests/fixes/test_e4_acceptance.py:61:        self.write(self.broll / "job.json", self.job)
08-audit/gate-tests/fixes/test_e4_acceptance.py:62:        self.write(self.broll / "weekly-cap.json", {"caps": {"higgsfield_needs_owner_request": True}})
08-audit/gate-tests/fixes/test_e4_acceptance.py:64:        self.broll.joinpath("cost-probe.txt").write_text(probe)
08-audit/gate-tests/fixes/test_e4_acceptance.py:85:        hooks = [{"aspect": "16x9", "scene": "hook", "source": "broll-01", "sha256": self.clip}]
08-audit/gate-tests/fixes/test_e4_acceptance.py:88:        self.write(dest / "manifest.json", {"ai_generated": True, "higgsfield": [self.h], "hook_media": hooks})
08-audit/gate-tests/fixes/test_e4_acceptance.py:98:        self.write(dest / "manifest.json", {"ai_generated": True, "higgsfield": [self.h], "unused": self.clip})
08-audit/gate-tests/fixes/test_e4_acceptance.py:127:                self.write(self.broll / "job.json", {**self.job, "params": params})
08-audit/gate-tests/fixes/test_e4_acceptance.py:131:        self.write(self.broll / "job.json", {**self.job, "params": {"prompt": "A different prompt"}})
08-audit/gate-tests/fixes/test_e4_acceptance.py:135:        self.write(self.broll / "weekly-cap.json", {"caps": {"higgsfield_needs_owner_request": True,
08-audit/gate-tests/fixes/test_e4_acceptance.py:144:                self.write(self.broll / "weekly-cap.json", {"caps": caps})
08-audit/gate-tests/fixes/test_e4_acceptance.py:184:                self.broll.joinpath("cost-probe.txt").write_text(probe)
08-audit/gate-tests/fixes/test_e4_acceptance.py:191:        self.broll.joinpath("cost-probe.txt").write_text(
08-audit/gate-tests/fixes/test_e4_acceptance.py:234:                     "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0", str(self.broll / "clip.mp4")])
08-audit/gate-tests/fixes/test_e4_acceptance.py:236:        self.write(self.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.h],
08-audit/gate-tests/fixes/test_e4_acceptance.py:239:        shutil.copyfile(self.broll / "clip.mp4", self.ctx.O / "day01/v1/final-9x16.mp4")
08-audit/gate-tests/fixes/test_e4_probe_and_spend_binding.py:32:        self.broll = self.root / e4.B
08-audit/gate-tests/fixes/test_e4_probe_and_spend_binding.py:33:        self.broll.mkdir(parents=True)
08-audit/gate-tests/fixes/test_e4_probe_and_spend_binding.py:34:        (self.broll / "clip.mp4").write_bytes(b"unrelated media is not under test")
08-audit/gate-tests/fixes/test_e4_probe_and_spend_binding.py:51:        (self.broll / name).write_text(json.dumps(value))
08-audit/gate-tests/fixes/test_e4_probe_and_spend_binding.py:59:        (self.broll / "cost-probe.txt").write_text(text)
08-audit/gate-tests/fixes/test_e4_reservations_and_versions.py:20:from stills import broll
08-audit/gate-tests/fixes/test_e4_reservations_and_versions.py:37:            self.finished = broll.bind_ledger(self.store, {"reservation_row_id": self.reservation["id"]}, "fixture-job")
08-audit/gate-tests/fixes/test_e4_sol_findings.py:27:        self.f.write(self.f.broll / "job.json", self.f.job)
08-audit/gate-tests/fixes/test_e4_sol_findings.py:35:        self.f.broll.joinpath("cost-probe.txt").write_text(probe)
08-audit/gate-tests/fixes/test_e4_sol_findings.py:69:                       "-c:v", "libx264", "-preset", "ultrafast", str(self.f.broll / "prefix.mp4")])
08-audit/gate-tests/fixes/test_e4_sol_findings.py:70:        concat = self.f.broll / "source.txt"
08-audit/gate-tests/fixes/test_e4_sol_findings.py:71:        concat.write_text("".join(f"file '{p}'\n" for p in (self.f.broll / "prefix.mp4", self.f.source / "clip.mp4")))
08-audit/gate-tests/fixes/test_e4_sol_findings.py:72:        self.f.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(self.f.broll / "clip.mp4")])
08-audit/gate-tests/fixes/test_e4_sol_findings.py:78:        self.f.clip = self.f.ctx.sha(self.f.broll / "clip.mp4")
08-audit/gate-tests/fixes/test_e4_sol_findings.py:79:        self.f.write(self.f.broll / "manifest.json", {"ai_generated": True, "higgsfield": [self.f.h],
08-audit/gate-tests/fixes/test_e4_sol_findings.py:83:        dest = self.f.broll.with_name("broll-02")
08-audit/gate-tests/fixes/test_e4_sol_findings.py:84:        self.f.broll.rename(dest)
08-audit/gate-tests/fixes/test_e4_sol_findings.py:85:        self.f.broll = dest
08-audit/gate-tests/fixes/test_e4_sol_findings.py:89:            hook["source"] = "broll-02"
08-audit/gate-tests/fixes/test_e4_sol_findings.py:92:    def test_only_broll_two_with_declared_product_consumer_passes(self):
08-audit/gate-tests/fixes/test_e4_sol_findings.py:96:    def test_unused_broll_one_cannot_hide_valid_broll_two(self):
08-audit/gate-tests/fixes/test_e4_sol_findings.py:98:        unused = self.f.broll.with_name("broll-01")
08-audit/gate-tests/fixes/test_e4_sol_findings.py:103:    def test_only_broll_two_with_decoded_day_consumer_passes(self):
08-audit/gate-tests/fixes/test_e4_sol_findings.py:108:    def test_declared_broll_two_with_unrelated_render_fails(self):
08-audit/gate-tests/fixes/test_e4_sol_findings.py:113:    def test_no_generated_clips_fails(self):
08-audit/gate-tests/fixes/test_e4_sol_findings.py:114:        shutil.rmtree(self.f.broll)
08-audit/gate-tests/fixes/test_g1_acceptance.py:105:        return g1.replay_bad(doc, self.summaries, dropped=dropped)
08-audit/gate-tests/fixes/test_g1_embedded_and_selected_run.py:55:                return SimpleNamespace(ok=False, rc=1, out="replay not exercised")
08-audit/gate-tests/fixes/test_g2_polite_conditional_quotes.py:26:        for request in ("Kindly call me tomorrow.", "Kindly phone me tomorrow.",
08-audit/gate-tests/fixes/test_h1_repeated_origins_and_blank_csv.py:1:"""H1's replay source sink accepts repeated evidence and skips blank CSV rows."""
08-audit/gate-tests/fixes/test_h1_repeated_origins_and_blank_csv.py:14:SPEC = importlib.util.spec_from_file_location("h1_replay_sources", ENGINE / "08-audit/checks/H1.py")
08-audit/gate-tests/fixes/test_h1_repeated_origins_and_blank_csv.py:21:        tmp = tempfile.TemporaryDirectory(prefix="h1-replay-sources-")
08-audit/gate-tests/fixes/test_h1_repeated_origins_and_blank_csv.py:34:        (self.base / "replay.json").write_text(json.dumps({"files": entries}))
08-audit/gate-tests/fixes/test_h1_source_identity.py:19:EXPORTS = "03-pipelines/measure/replay"
08-audit/gate-tests/fixes/test_h2_css_and_markdown.py:17:    def test_generated_wrong_values_cannot_replace_or_extend_correct_digits(self):
08-audit/gate-tests/fixes/test_h2_css_and_markdown.py:29:    def test_generated_digits_follow_before_text_after_order(self):
08-audit/gate-tests/fixes/test_h2_css_and_markdown.py:33:    def test_generated_content_uses_computed_attributes_and_visibility(self):
08-audit/gate-tests/fixes/test_h2_css_and_markdown.py:73:    def test_delegated_check_rejects_generated_replacement(self):
08-audit/gate-tests/fixes/test_h2_css_and_markdown.py:92:    def test_generated_shared_fields_match_canonical_source_values(self):
08-audit/gate-tests/fixes/test_h2_reading_order_and_visibility.py:26:    def test_ordered_nested_and_generated_digits_remain_valid(self):
08-audit/gate-tests/fixes/test_h2_rendered_sql_order_fonts.py:55:    def test_css_generated_sql_cannot_extend_a_correct_query(self):
08-audit/gate-tests/fixes/test_h2_sol_findings.py:16:from measure import replay
08-audit/gate-tests/fixes/test_h2_sol_findings.py:95:        replay.run(self.store, log=lambda _: None)
08-audit/gate-tests/fixes/test_hg5_acceptance.py:28:                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
08-audit/gate-tests/fixes/test_hg5_acceptance.py:273:                           "Higgsfield was not used. Later generated with Higgsfield.",
08-audit/gate-tests/fixes/test_hg5_acceptance.py:283:        self.rights["source"] = "Higgsfield generated clip"
08-audit/gate-tests/fixes/test_hg5_acceptance.py:384:        for disclosure in (f"{negative}; generated with Higgsfield.",
08-audit/gate-tests/fixes/test_hg5_acceptance.py:385:                           f"{negative} and generated with Higgsfield.",
08-audit/gate-tests/fixes/test_hg5_acceptance.py:397:                self.rights[field] = ["Higgsfield generated media"] if field == "inputs" else "Higgsfield generated media"
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:29:                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:99:    def test_licensed_voiceovers_directory_is_not_a_version(self):
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:100:        self.write(self.day / "voiceovers/rights.json", self.rights)
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:101:        self.write(self.day / "voiceovers/take.wav", "audio")
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:28:                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:98:                           "Higgsfield was not used in this video; generated with Higgsfield.",
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:105:                          field: ["Higgsfield generated footage"] if field == "inputs" else "Higgsfield generated footage"}
08-audit/gate-tests/fixes/test_hg6_acceptance.py:1:"""HG6 sink regressions: local media only; Jev's external boundary is replaced."""
08-audit/gate-tests/fixes/test_hg6_acceptance.py:21:spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:22:hg6 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:23:spec.loader.exec_module(hg6)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:31:        shared = Shared(self.root, "hg6-test")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:33:        self.ctx = Ctx(shared, "HG6")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:45:        self.pack = self.ctx.path(hg6.daylib.rel("v1"))
08-audit/gate-tests/fixes/test_hg6_acceptance.py:47:        wav = raw / "voice.wav"
08-audit/gate-tests/fixes/test_hg6_acceptance.py:57:        self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
08-audit/gate-tests/fixes/test_hg6_acceptance.py:78:            "ai_generated": master, "postable": not master})
08-audit/gate-tests/fixes/test_hg6_acceptance.py:79:        self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
08-audit/gate-tests/fixes/test_hg6_acceptance.py:88:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:99:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:110:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:113:    def test_unchanged_synthetic_rehearsal_replays_successfully(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:115:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:120:        product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:123:        self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
08-audit/gate-tests/fixes/test_hg6_acceptance.py:126:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:131:        audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:134:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:145:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:148:    def voice_part(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:149:        with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:150:            result = hg6.run(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:153:    def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:159:        self.assertTrue(self.voice_part()["ok"])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:161:    def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:166:        self.assertFalse(self.voice_part()["ok"])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:168:    def test_cut_proxy_audio_replays_from_verified_final(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:171:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:174:    def test_cut_outside_day1_receives_the_same_source_replay(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:176:        other = self.ctx.path(f"{hg6.O}/day02/v1")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:181:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:185:    def test_original_excerpt_audio_replays_from_verified_source(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:204:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:207:    def test_phone_consent_must_match_the_verified_source_record(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:214:        self.assertFalse(self.voice_part()["ok"])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:223:        self.pack = self.ctx.path(f"{hg6.O}/product")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:243:        work = self.root / "replay"
08-audit/gate-tests/fixes/test_hg6_acceptance.py:245:        media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
08-audit/gate-tests/fixes/test_hg6_acceptance.py:246:        return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:281:        path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:292:        with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
08-audit/gate-tests/fixes/test_hg6_acceptance.py:293:             patch.object(hg6.checklib, "jev_noul", side_effect=jev):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:294:            return hg6.visual_parts(self.ctx, self.root / "frames")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:296:    def test_generated_face_in_product_film_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:299:    def test_generated_face_in_still_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:302:    def test_day1_generated_screen_without_person_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:314:        folder = self.ctx.path("assets/generated/extra")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:321:        self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
08-audit/gate-tests/fixes/test_hg6_acceptance.py:323:        return hg6.job_part(self.ctx, [folder])[1]
08-audit/gate-tests/fixes/test_hg6_acceptance.py:338:        folder = self.ctx.path("assets/generated/extra")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:339:        output = self.ctx.path(f"{hg6.O}/product/manifest.json")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:341:        self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:343:    def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:345:        folder = self.ctx.path("assets/generated/orphan")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:349:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:351:    def test_shipped_generated_input_needs_its_own_job_reference(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:353:        original = self.ctx.path("assets/generated/extra")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:354:        folder = self.ctx.path("assets/generated/second")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:362:        manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:366:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:368:    def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:370:        clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:372:        shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:373:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_acceptance.py:375:    def test_generated_asset_input_hash_must_match_its_job(self):
08-audit/gate-tests/fixes/test_hg6_acceptance.py:377:        folder = self.ctx.path("assets/generated/extra")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:378:        self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
08-audit/gate-tests/fixes/test_hg6_acceptance.py:380:        manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
08-audit/gate-tests/fixes/test_hg6_acceptance.py:382:        doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
08-audit/gate-tests/fixes/test_hg6_acceptance.py:384:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:1:"""HG6 inventories renamed generations and replays edits across shared assets."""
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:10:    "hg6_replay_base", Path(__file__).with_name("test_hg6_scope_and_derivation.py"))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:13:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:21:        orphan = self.root / "assets/generated/orphan"
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:24:        self.write(orphan / "manifest.json", {"ai_generated": True})
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:25:        self.assertIn(orphan, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:26:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:30:        orphan = self.root / "assets/generated/orphan"
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:31:        self.write(orphan / "manifest.json", {"ai_generated": True})
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:32:        self.assertIn(orphan, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:33:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:37:        g = self.root / "assets/generated/extra"
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:39:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:44:        (self.root / "assets/generated/extra/take.webm").write_bytes(b"another-generation")
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:45:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:54:    generated_input = base.Derivation.generated_input
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:76:    def test_hashed_generated_source_in_configured_assets_symlink_passes(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:78:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:98:            hg6._source(self.ctx, self.output.parent, self.man)
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:115:        clip = self.root / "assets/generated/extra/clip.mp4"
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:132:    def test_scaled_proxy_replays_from_verified_final(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:134:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:141:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:1:"""HG6 selected-run inventory, staged camera footage and per-output lineage."""
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:9:    "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:12:base, hg6 = lineage.base, lineage.hg6
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:17:        shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:19:        self.ctx = base.Ctx(shared, "HG6")
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:29:        with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:30:             patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:32:             patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:35:            part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:43:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:49:        self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:59:    generated_input = lineage.VideoLineage.generated_input
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:66:        doc["kind"] = "phone_footage"
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:68:        self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:77:    def test_verified_staged_camera_clip_is_not_a_generated_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:79:        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:86:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:92:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:95:    def test_generated_manifest_overrides_a_camera_claim(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:97:        self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:98:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:105:            "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:106:        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:112:            "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:113:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:115:    def test_unrecorded_clip_still_requires_a_generated_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:117:        orphan = self.root / "assets/generated/orphan/clip.mp4"
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:120:        self.assertIn(orphan.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:123:    def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:132:    def test_a_generated_input_does_not_prove_an_unrelated_output(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:134:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:144:    def test_remux_of_declared_generated_source_keeps_its_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:146:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:165:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:1:"""HG6 replay identity, EOF sampling and additional-video sink regressions."""
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:9:    "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:12:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:20:        with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:22:            return hg6.visual_parts(self.ctx, self.root / "frames")
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:24:    def test_nested_final_basename_cannot_inherit_replayed_audio(self):
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:30:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:34:        final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:49:        streams = hg6.checklib.probe(self.ctx, final)["streams"]
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:58:        self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:61:        self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:63:    def test_generated_extra_video_track_remains_rejected(self):
08-audit/gate-tests/fixes/test_hg6_sol_findings.py:64:        self.multitrack("assets/generated/extra/clip.mp4", "generated")
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:1:"""HG6 shipped-video lineage and authentic Day 1 footage regressions."""
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:9:    "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:12:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:22:        self.clip = self.ctx.path("assets/generated/extra/clip.mp4")
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:27:        self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:38:        return hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:40:    def generated_input(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:64:    def test_generated_source_with_matching_own_job_reference_is_accepted(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:66:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:69:    def test_generated_source_without_own_job_reference_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:71:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:76:    def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:78:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:84:    def test_generated_source_does_not_cover_a_changed_output(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:86:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:98:    def test_verified_recorded_source_needs_no_generated_job_reference(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:105:    def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:114:    def test_remuxed_generated_video_still_requires_source_and_own_job(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:119:        decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:130:        self.generated_input()
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:135:    def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:136:        final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:143:                for generated_person in (False, True):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:144:                    with self.subTest(generated_person=generated_person), \
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:145:                         patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:147:                         patch.object(hg6, "_grab", return_value=True), \
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:148:                         patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:149:                             k: .99 if k == "person" or (k == "genperson" and generated_person) else .01
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:151:                        part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:152:                        self.assertEqual(part[1], not generated_person, part)
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:132:        for asset in ("nested/card.JPEG", "nested/clip.MOV", "nested/voice.wav"):
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:138:        asset = self.write("07-outputs/selected-run/product/nested/voice.WAV", "audio fixture")
08-audit/gate-tests/fixes/test_hg8_acceptance.py:99:    def test_missing_replay_inputs_fail_before_any_tool_or_check_runs(self):
08-audit/gate-tests/fixes/test_hg8_acceptance.py:107:                hg8.replay_child(root, packet, report)
08-audit/gate-tests/fixes/test_hg8_acceptance.py:113:    def test_empty_replay_retains_only_inputs_and_compares_all_rows(self):
08-audit/gate-tests/fixes/test_hg8_acceptance.py:134:                replayed = {i: dict(r, passed=True) for i, r in records.items()}
08-audit/gate-tests/fixes/test_hg8_acceptance.py:135:                replayed["A11"]["parts"] = [{"name": "rebuilt", "ok": False}]
08-audit/gate-tests/fixes/test_hg8_acceptance.py:136:                report.write_text(json.dumps({"parts": [["builders", True, ""]], "rows": replayed}))
08-audit/gate-tests/fixes/test_hg8_acceptance.py:142:                parts = hg8.full_replay(ctx, list(records))
08-audit/gate-tests/fixes/test_hg8_astra_rebuild.py:124:    def test_replay_stages_raw_audit_dependencies_without_saved_verdicts(self):
08-audit/gate-tests/fixes/test_hg8_astra_rebuild.py:152:    def test_full_replay_packet_stages_astra_but_leaves_scratch_audit_empty(self):
08-audit/gate-tests/fixes/test_hg8_astra_rebuild.py:173:            parts = hg8.full_replay(ctx, list(recs))
08-audit/gate-tests/fixes/test_hg8_astra_rebuild.py:202:            hg8.replay_child(self.root, packet, report)
08-audit/gate-tests/fixes/test_hg8_replay_context.py:1:"""Offline HG8 replay regressions; builders and verifier execution are replaced."""
08-audit/gate-tests/fixes/test_hg8_replay_context.py:19:spec = importlib.util.spec_from_file_location("hg8_replay_context", ENGINE / "08-audit/checks/HG8.py")
08-audit/gate-tests/fixes/test_hg8_replay_context.py:84:                hg8.replay_child(root, packet, report)
08-audit/gate-tests/fixes/test_hg8_replay_context.py:90:    def test_saved_revision_is_replayed_after_v1_before_inventory(self):
08-audit/gate-tests/fixes/test_hg8_replay_context.py:93:        inventory = next(p for p in doc["parts"] if p[0] == "every saved output is regenerated from inputs")
08-audit/gate-tests/fixes/test_hg8_replay_context.py:122:        inventory = next(p for p in doc["parts"] if p[0] == "every saved output is regenerated from inputs")
08-audit/gate-tests/fixes/test_hg8_replay_context.py:177:                hg8.full_replay(ctx, list(recs))
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:21:spec = importlib.util.spec_from_file_location("hg8_replay_regressions", ENGINE / "08-audit/checks/HG8.py")
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:39:            home, scratch = base / "home", base / "replay"
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:114:    def test_all_model_runner_paths_use_replay_and_keep_adapter_policy(self):
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:122:        call = hg8.replay_model_calls(tapes, models.call_model)
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:163:                parts = hg8.full_replay(ctx, ids)
08-audit/gate-tests/fixes/test_hg8_replay_regressions.py:168:                self.assertTrue(hg8.full_replay(ctx, ids)[-1][1])
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:83:    def test_shared_and_direct_image_transports_replay_only_matching_bytes(self):
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:86:            png = base / "regenerated.png"
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:99:            bindir = hg8.install_jev_replay(base, ENGINE, packet)
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:110:                self.assertTrue((base / "jev-replay-misses").is_file())
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:121:            bindir = hg8.install_jev_replay(base, ENGINE, packet)
08-audit/gate-tests/fixes/test_hg8_sol_findings.py:124:            self.assertTrue((base / "jev-replay-misses").is_file())
08-audit/gate-tests/fixes/test_i1_acceptance.py:300:            core.lock_ballot(self.pack, j, self.ballot(j, cand_dim={"voice": 1} if low else None))
08-audit/gate-tests/fixes/test_i1_history_and_prompts.py:159:    def test_replayed_old_successes_cannot_hide_new_failure(self):
08-audit/gate-tests/fixes/test_i4_sol_findings.py:118:    def test_ffprobe_replay_cannot_follow_a_playlist_outside_the_snapshot(self):
08-audit/gate-tests/fixes/test_i4_sol_findings.py:126:    def test_replay_uses_a_temporary_copy_and_minimal_environment(self):
08-audit/gate-tests/fixes/test_i4_sol_findings.py:129:        def replay(argv, **kwargs):
08-audit/gate-tests/fixes/test_i4_sol_findings.py:137:        with mock.patch.object(i4.subprocess, "run", side_effect=replay):
08-audit/gate-tests/fixes/test_k1_binary_flags_traffic_delivery.py:114:                                    "stdout": "physical123 device usb:1-1 product:phone model:Phone\n"},
08-audit/gate-tests/fixes/test_k1_binary_flags_traffic_delivery.py:135:                json.dumps({"phone_delivery": self.delivery if delivery is None else delivery}) + "\nRESULT b: FAIL\n")
08-audit/gate-tests/fixes/test_k1_binary_flags_traffic_delivery.py:157:        self.assertTrue(k1._phone_delivery(delivery, self.card))
08-audit/gate-tests/fixes/test_k1_binary_flags_traffic_delivery.py:174:    def test_failed_phone_delivery_still_requires_named_and_live_closure(self):
08-audit/gate-tests/fixes/test_k1_run_identity_and_pin.py:101:            if "_analytics_replay" in argv[3]:
08-audit/gate-tests/fixes/test_p02_review_fixes.py:330:        self.assertTrue(r.get("replayed"))
08-audit/gate-tests/fixes/test_p02_review_fixes.py:331:        self.assertTrue(self.authorize(env).allowed, "the newer approval must survive a replay")
08-audit/gate-tests/fixes/test_p02_review_fixes.py:343:        self.assertTrue(self.decide(card, rj).get("replayed"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes/*hg6*' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/fixes/test_hg6_acceptance.py
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py
08-audit/gate-tests/fixes/test_hg6_sol_findings.py
08-audit/gate-tests/fixes/test_hg6_video_lineage.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 99ms:
     1  """HG6 replay identity, EOF sampling and additional-video sink regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class ReviewRegressions(base.Fixture):
    17      ff = base.Audio.ff
    18  
    19      def visual(self):
    20          with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    21                  key: .01 for key in questions}):
    22              return hg6.visual_parts(self.ctx, self.root / "frames")
    23  
    24      def test_nested_final_basename_cannot_inherit_replayed_audio(self):
    25          base.Audio.fixture(self)
    26          extra = self.pack / "extra/final-9x16.mp4"
    27          extra.parent.mkdir()
    28          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
    29                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", extra)
    30          parts = hg6.provenance_parts(self.ctx)
    31          self.assertTrue(any(self.ctx.rel(extra) in name and not ok for name, ok, _ in parts), parts)
    32  
    33      def test_twenty_second_day_clip_decodes_every_sample_before_eof(self):
    34          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
    35          final.parent.mkdir(parents=True)
    36          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=20", "-c:v", "libx264", final)
    37          parts = self.visual()
    38          selected = [(name, ok, detail) for name, ok, detail in parts if "Day 1" in name or "shipped" in name]
    39          self.assertEqual(len(selected), 2)
    40          self.assertTrue(all(ok for _, ok, _ in selected), selected)
    41  
    42      def multitrack(self, relative, group):
    43          final = self.ctx.path(relative)
    44          final.parent.mkdir(parents=True)
    45          self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=24",
    46                  "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=24",
    47                  "-map", "0:v:0", "-map", "1:v:0", "-c:v", "libx264",
    48                  "-disposition:v:0", "default", "-disposition:v:1", "0", final)
    49          streams = hg6.checklib.probe(self.ctx, final)["streams"]
    50          self.assertEqual(sum(s["codec_type"] == "video" for s in streams), 2)
    51          parts = self.visual()
    52          selected = [(name, ok, detail) for name, ok, detail in parts
    53                      if name.startswith(f"fresh Jev frames from every {group} file")]
    54          self.assertEqual(len(selected), 1)
    55          self.assertFalse(selected[0][1], selected)
    56  
    57      def test_shipped_extra_video_track_cannot_bypass_scan(self):
    58          self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")
    59  
    60      def test_day_extra_video_track_cannot_bypass_scan(self):
    61          self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")
    62  
    63      def test_generated_extra_video_track_remains_rejected(self):
    64          self.multitrack("assets/generated/extra/clip.mp4", "generated")
    65  
    66  
    67  if __name__ == "__main__":
    68      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
     1  """HG6 shipped-video lineage and authentic Day 1 footage regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class VideoLineage(base.Fixture):
    17      ff = base.Audio.ff
    18      job = base.VisualAndJobs.job
    19  
    20      def fixture(self):
    21          self.assertTrue(self.job())
    22          self.clip = self.ctx.path("assets/generated/extra/clip.mp4")
    23          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
    24          intent = self.ctx.json(self.clip.parent / "intent.json")
    25          intent["clip_sha256"] = self.ctx.sha(self.clip)
    26          self.write(self.clip.parent / "intent.json", intent)
    27          self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
    28          self.output.parent.mkdir(parents=True)
    29          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", self.output)
    30          self.manifest = self.output.parent / "manifest.json"
    31          self.man = {"outputs": [{"path": self.output.name, "sha256": self.ctx.sha(self.output)}]}
    32          self.record()
    33  
    34      def record(self):
    35          self.write(self.manifest, self.man)
    36  
    37      def part(self):
    38          return hg6.job_part(self.ctx, hg6.generated(self.ctx))
    39  
    40      def generated_input(self):
    41          self.man["inputs"] = [{"path": str(self.clip), "sha256": self.ctx.sha(self.clip), "role": "b-roll"}]
    42          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    43          self.record()
    44  
    45      def recorded_input(self):
    46          source = self.root / "assets/raw/day-01/source.mp4"
    47          source.parent.mkdir(parents=True)
    48          self.ff("-f", "lavfi", "-i", "color=blue:s=64x64:r=10:d=1", "-c:v", "libx264", source)
    49          self.write(source.parent / "source.json", {"file": source.name, "sha256": self.ctx.sha(source)})
    50          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source), "role": "source-footage"}]
    51          self.record()
    52          return source
    53  
    54      def test_unknown_video_with_only_a_hashed_output_is_rejected(self):
    55          self.fixture()
    56          self.assertFalse(self.part()[1])
    57  
    58      def test_unrelated_own_job_reference_does_not_prove_video_lineage(self):
    59          self.fixture()
    60          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    61          self.record()
    62          self.assertFalse(self.part()[1])
    63  
    64      def test_generated_source_with_matching_own_job_reference_is_accepted(self):
    65          self.fixture()
    66          self.generated_input()
    67          self.assertTrue(self.part()[1], self.part())
    68  
    69      def test_generated_source_without_own_job_reference_is_rejected(self):
    70          self.fixture()
    71          self.generated_input()
    72          self.man.pop("higgsfield")
    73          self.record()
    74          self.assertFalse(self.part()[1])
    75  
    76      def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
    77          self.fixture()
    78          self.generated_input()
    79          extra = self.output.parent / "nested/extra.mp4"
    80          extra.parent.mkdir()
    81          extra.write_bytes(b"unlisted-video")
    82          self.assertFalse(self.part()[1])
    83  
    84      def test_generated_source_does_not_cover_a_changed_output(self):
    85          self.fixture()
    86          self.generated_input()
    87          self.output.write_bytes(b"changed-video")
    88          self.assertFalse(self.part()[1])
    89  
    90      def test_nonmedia_hash_cannot_substitute_for_a_video_source(self):
    91          self.fixture()
    92          source = self.root / "script.json"
    93          source.write_text("{}")
    94          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source)}]
    95          self.record()
    96          self.assertFalse(self.part()[1])
    97  
    98      def test_verified_recorded_source_needs_no_generated_job_reference(self):
    99          self.fixture()
   100          source = self.recorded_input()
   101          self.assertTrue(self.part()[1], self.part())
   102          source.write_bytes(b"changed-source")
   103          self.assertFalse(self.part()[1])
   104  
   105      def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
   106          self.fixture()
   107          self.recorded_input()
   108          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   109          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   110          self.record()
   111          self.assertFalse(self.part()[1])
   112  
   113      @unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
   114      def test_remuxed_generated_video_still_requires_source_and_own_job(self):
   115          self.fixture()
   116          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
   117          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   118          self.assertNotEqual(self.ctx.sha(self.clip), self.ctx.sha(self.output))
   119          decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
   120                                      "-f", "hash", "-hash", "sha256", "-"])
   121                     for path in (self.clip, self.output)]
   122          self.assertEqual(decoded[0], decoded[1])
   123          intent_path = self.clip.parent / "intent.json"
   124          intent = self.ctx.json(intent_path)
   125          intent["clip_sha256"] = self.ctx.sha(self.clip)
   126          self.write(intent_path, intent)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          self.assertFalse(self.part()[1])
   130          self.generated_input()
   131          self.assertTrue(self.part()[1], self.part())
   132  
   133  
   134  class DayFootage(base.Fixture):
   135      def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
   136          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
   137          final.parent.mkdir(parents=True)
   138          final.write_bytes(b"camera-footage")
   139          for rights in ({}, {"source": "camera recording of Alex speaking"},
   140                         {"source": "founder filmed on camera"}):
   141              with self.subTest(rights=rights):
   142                  self.write(final.parent / "rights.json", rights)
   143                  for generated_person in (False, True):
   144                      with self.subTest(generated_person=generated_person), \
   145                           patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
   146                               "streams": [{"codec_type": "video"}]}), \
   147                           patch.object(hg6, "_grab", return_value=True), \
   148                           patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
   149                               k: .99 if k == "person" or (k == "genperson" and generated_person) else .01
   150                               for k in questions}):
   151                          part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])
   152                          self.assertEqual(part[1], not generated_person, part)
   153  
   154  
   155  if __name__ == "__main__":
   156      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/*hg6* 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     388 08-audit/gate-tests/fixes/test_hg6_acceptance.py
     145 08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py
     172 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py
      68 08-audit/gate-tests/fixes/test_hg6_sol_findings.py
     156 08-audit/gate-tests/fixes/test_hg6_video_lineage.py
      14 08-audit/gate-tests/conftest.py
     943 total

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 181 360' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 259ms:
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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 361 388' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 53ms:
     1  """HG6 inventories renamed generations and replays edits across shared assets."""
     2  import importlib.util
     3  import shutil
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from unittest.mock import patch
     8  
     9  spec = importlib.util.spec_from_file_location(
    10      "hg6_replay_base", Path(__file__).with_name("test_hg6_scope_and_derivation.py"))
    11  base = importlib.util.module_from_spec(spec)
    12  spec.loader.exec_module(base)
    13  hg6 = base.hg6
    14  
    15  
    16  class Inventory(base.base.Fixture):
    17      job = base.base.VisualAndJobs.job
    18  
    19      def test_renamed_orphan_generation_fails_job_gate(self):
    20          self.assertTrue(self.job())
    21          orphan = self.root / "assets/generated/orphan"
    22          orphan.mkdir()
    23          (orphan / "take.webm").write_bytes(b"unrecorded-generation")
    24          self.write(orphan / "manifest.json", {"ai_generated": True})
    25          self.assertIn(orphan, hg6.generated(self.ctx))
    26          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    27  
    28      def test_generation_manifest_without_media_still_requires_records(self):
    29          self.assertTrue(self.job())
    30          orphan = self.root / "assets/generated/orphan"
    31          self.write(orphan / "manifest.json", {"ai_generated": True})
    32          self.assertIn(orphan, hg6.generated(self.ctx))
    33          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    34  
    35      def test_renamed_generation_with_matching_job_records_passes(self):
    36          self.assertTrue(self.job())
    37          g = self.root / "assets/generated/extra"
    38          (g / "clip.mp4").rename(g / "take.webm")
    39          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    40          self.assertTrue(part[1], part)
    41  
    42      def test_second_unrecorded_video_in_a_job_directory_fails(self):
    43          self.assertTrue(self.job())
    44          (self.root / "assets/generated/extra/take.webm").write_bytes(b"another-generation")
    45          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    46  
    47  
    48  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    49  class SharedAssets(base.base.Fixture):
    50      ff = base.Derivation.ff
    51      job = base.Derivation.job
    52      fixture = base.Derivation.fixture
    53      recorded_input = base.Derivation.recorded_input
    54      generated_input = base.Derivation.generated_input
    55      record = base.Derivation.record
    56      part = base.Derivation.part
    57  
    58      def share(self):
    59          outside = tempfile.TemporaryDirectory()
    60          self.addCleanup(outside.cleanup)
    61          assets = self.root / "assets"
    62          shared = Path(outside.name) / "assets"
    63          assets.rename(shared)
    64          assets.symlink_to(shared, target_is_directory=True)
    65  
    66      def test_hashed_recorded_source_in_configured_assets_symlink_passes(self):
    67          self.fixture()
    68          source = self.recorded_input()
    69          shutil.copyfile(source, self.output)
    70          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    71          self.record()
    72          self.share()
    73          part = self.part()
    74          self.assertTrue(part[1], part)
    75  
    76      def test_hashed_generated_source_in_configured_assets_symlink_passes(self):
    77          self.fixture()
    78          self.generated_input()
    79          shutil.copyfile(self.clip, self.output)
    80          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    81          self.record()
    82          self.share()
    83          part = self.part()
    84          self.assertTrue(part[1], part)
    85  
    86      def test_symlink_beyond_configured_assets_root_is_rejected(self):
    87          self.fixture()
    88          source = self.recorded_input()
    89          self.share()
    90          outside = tempfile.TemporaryDirectory()
    91          self.addCleanup(outside.cleanup)
    92          target = Path(outside.name) / "source.mp4"
    93          shutil.copyfile(source, target)
    94          self.write(target.parent / "source.json", self.ctx.json(source.parent / "source.json"))
    95          source.unlink()
    96          source.symlink_to(target)
    97          with self.assertRaises(ValueError):
    98              hg6._source(self.ctx, self.output.parent, self.man)
    99          self.assertFalse(self.part()[1])
   100  
   101  
   102  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   103  class ProxyReplay(base.base.Fixture):
   104      ff = base.base.Audio.ff
   105      job = base.base.VisualAndJobs.job
   106  
   107      def fixture(self):
   108          from cut import render
   109          self.assertTrue(self.job())
   110          self.pack = self.ctx.O / "cut"
   111          self.pack.mkdir()
   112          self.src = self.root / "assets/raw/source.mp4"
   113          self.src.parent.mkdir(parents=True)
   114          self.ff("-f", "lavfi", "-i", "testsrc2=s=96x128:r=30:d=1", "-c:v", "libx264", self.src)
   115          clip = self.root / "assets/generated/extra/clip.mp4"
   116          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=1", "-c:v", "libx264", clip)
   117          intent = self.ctx.json(clip.parent / "intent.json")
   118          intent["clip_sha256"] = self.ctx.sha(clip)
   119          self.write(clip.parent / "intent.json", intent)
   120          self.write(self.src.parent / "source.json", {"file": self.src.name, "sha256": self.ctx.sha(self.src)})
   121          self.final = self.pack / "final-9x16.mp4"
   122          shutil.copyfile(self.src, self.final)
   123          self.proxy = self.pack / "proxy-480.mp4"
   124          render.make_proxy(self.final, self.proxy)
   125          self.man = {"pipeline": "cut", "inputs": [{"role": "source-footage", "path": str(self.src), "sha256": self.ctx.sha(self.src)}]}
   126          self.record()
   127  
   128      def record(self):
   129          self.man["outputs"] = [{"path": p.name, "sha256": self.ctx.sha(p)} for p in (self.final, self.proxy)]
   130          self.write(self.pack / "manifest.json", self.man)
   131  
   132      def test_scaled_proxy_replays_from_verified_final(self):
   133          self.fixture()
   134          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
   135          self.assertTrue(part[1], part)
   136  
   137      def test_substituted_proxy_fails_even_with_updated_output_hash(self):
   138          self.fixture()
   139          self.ff("-f", "lavfi", "-i", "color=red:s=480x854:r=30:d=1", "-c:v", "libx264", self.proxy)
   140          self.record()
   141          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   142  
   143  
   144  if __name__ == "__main__":
   145      unittest.main()

 succeeded in 70ms:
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

 succeeded in 70ms:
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

 succeeded in 72ms:
     1  """HG6 selected-run inventory, staged camera footage and per-output lineage."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
    10  lineage = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(lineage)
    12  base, hg6 = lineage.base, lineage.hg6
    13  
    14  
    15  class SelectedRun(base.Fixture):
    16      def select(self):
    17          shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
    18          self.addCleanup(shared.close)
    19          self.ctx = base.Ctx(shared, "HG6")
    20  
    21      def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
    22          default = self.ctx.O / "product/film.mp4"
    23          default.parent.mkdir(parents=True)
    24          default.write_bytes(b"real-ui")
    25          self.select()
    26          selected = self.ctx.O / "product/film.mp4"
    27          selected.parent.mkdir(parents=True)
    28          selected.write_bytes(b"face")
    29          with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
    30               patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
    31                   "streams": [{"codec_type": "video"}]}), \
    32               patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    33                   q: .99 if q == "genperson" and next(iter(images.values())).read_bytes() == b"face" else .01
    34                   for q in questions}):
    35              part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
    36          self.assertFalse(part[1], part)
    37  
    38      def test_selected_job_inventory_cannot_borrow_default_manifest(self):
    39          self.assertTrue(base.VisualAndJobs.job(self))
    40          self.select()
    41          self.write(self.ctx.O / "product/manifest.json", {"higgsfield": [
    42              {"job_id": "unknown-job", "credits": 4.5, "prompt": "abstract light"}]})
    43          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    44          self.assertFalse(part[1], part)
    45  
    46      def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
    47          self.select()
    48          self.write(self.root / "07-outputs/manifest.json", {})
    49          self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
    50  
    51  
    52  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    53  class Derivation(base.Fixture):
    54      ff = base.Audio.ff
    55      job = base.VisualAndJobs.job
    56      fixture = lineage.VideoLineage.fixture
    57      record = lineage.VideoLineage.record
    58      part = lineage.VideoLineage.part
    59      generated_input = lineage.VideoLineage.generated_input
    60      recorded_input = lineage.VideoLineage.recorded_input
    61  
    62      def stage_camera(self):
    63          self.fixture()
    64          source = self.recorded_input()
    65          doc = self.ctx.json(source.parent / "source.json")
    66          doc["kind"] = "phone_footage"
    67          self.write(source.parent / "source.json", doc)
    68          self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
    69          self.staged.parent.mkdir(parents=True)
    70          shutil.copyfile(source, self.staged)
    71          self.write(self.staged.parents[1] / "manifest.json", {"inputs": self.man["inputs"]})
    72          # Keep the shipped fixture independently derived from its camera input.
    73          shutil.copyfile(source, self.output)
    74          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    75          self.record()
    76  
    77      def test_verified_staged_camera_clip_is_not_a_generated_job(self):
    78          self.stage_camera()
    79          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
    80          part = self.part()
    81          self.assertTrue(part[1], part)
    82  
    83      def test_staged_camera_claim_requires_matching_bytes(self):
    84          self.stage_camera()
    85          shutil.copyfile(self.clip, self.staged)
    86          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    87          self.assertFalse(self.part()[1])
    88  
    89      def test_generation_record_overrides_a_camera_claim(self):
    90          self.stage_camera()
    91          self.write(self.staged.parent / "job.json", {"id": "missing-intent"})
    92          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    93          self.assertFalse(self.part()[1])
    94  
    95      def test_generated_manifest_overrides_a_camera_claim(self):
    96          self.stage_camera()
    97          self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
    98          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    99          self.assertFalse(self.part()[1])
   100  
   101      def test_local_camera_source_record_is_sufficient_staging_provenance(self):
   102          self.stage_camera()
   103          (self.staged.parents[1] / "manifest.json").unlink()
   104          self.write(self.staged.parent / "source.json", {
   105              "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   106          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
   107  
   108      def test_local_camera_source_record_cannot_name_another_file(self):
   109          self.stage_camera()
   110          (self.staged.parents[1] / "manifest.json").unlink()
   111          self.write(self.staged.parent / "source.json", {
   112              "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   113          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
   114  
   115      def test_unrecorded_clip_still_requires_a_generated_job(self):
   116          self.fixture()
   117          orphan = self.root / "assets/generated/orphan/clip.mp4"
   118          orphan.parent.mkdir(parents=True)
   119          shutil.copyfile(self.clip, orphan)
   120          self.assertIn(orphan.parent, hg6.generated(self.ctx))
   121          self.assertFalse(self.part()[1])
   122  
   123      def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
   124          self.fixture()
   125          self.recorded_input()
   126          self.ff("-i", self.clip, "-vf", "scale=128:128", "-c:v", "libx264", self.output)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          part = self.part()
   130          self.assertFalse(part[1], part)
   131  
   132      def test_a_generated_input_does_not_prove_an_unrelated_output(self):
   133          self.fixture()
   134          self.generated_input()
   135          part = self.part()
   136          self.assertFalse(part[1], part)
   137  
   138      def test_recorded_input_does_not_prove_an_unrelated_output(self):
   139          self.fixture()
   140          self.recorded_input()
   141          part = self.part()
   142          self.assertFalse(part[1], part)
   143  
   144      def test_remux_of_declared_generated_source_keeps_its_job(self):
   145          self.fixture()
   146          self.generated_input()
   147          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   148          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   149          self.record()
   150          part = self.part()
   151          self.assertTrue(part[1], part)
   152  
   153  
   154  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   155  class SelectedAudio(base.Fixture):
   156      ff = base.Audio.ff
   157      select = SelectedRun.select
   158  
   159      def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
   160          self.select()
   161          base.Audio.fixture(self)
   162          audio = self.ctx.O / "extra/narration.m4a"
   163          audio.parent.mkdir(parents=True)
   164          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   165          parts = hg6.provenance_parts(self.ctx)
   166          selected = [p for p in parts if self.ctx.rel(audio) in p[0]]
   167          self.assertTrue(selected, parts)
   168          self.assertTrue(any(not p[1] for p in selected), selected)
   169  
   170  
   171  if __name__ == "__main__":
   172      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/render.py 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 31ms:
     1  """Render the scenes of one format, cache them by content hash, join them without re-encoding.
     2  
     3  Every scene is rendered by HyperFrames, then encoded once with one recipe (constant ~9 Mbps, 30 fps, a keyframe every
     4  second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
     5  track. A scene whose hash is unchanged is the very same file, so a revision of one scene leaves every other scene
     6  frame-identical by construction, and `check.py` proves it again from the shipped files with framemd5.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import os
    12  import shutil
    13  import time
    14  from pathlib import Path
    15  
    16  from _lib.atomic import atomic_write_json
    17  from _lib.hashing import sha256_file
    18  from _lib.paths import engine_root
    19  
    20  from . import plan, procs
    21  
    22  HF = plan.HF
    23  WORK_REL = "assets/product-work"
    24  FPS = 30
    25  VIDEO_BITRATE = "9000k"
    26  ENCODE_ARGS = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
    27                 "-b:v", VIDEO_BITRATE, "-minrate", VIDEO_BITRATE, "-maxrate", VIDEO_BITRATE, "-bufsize", "18000k",
    28                 "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-bf", "2",
    29                 "-x264-params", "nal-hrd=cbr:force-cfr=1:open-gop=0", "-an", "-movflags", "+faststart"]
    30  
    31  
    32  class RenderError(RuntimeError):
    33      pass
    34  
    35  
    36  def work_dir() -> Path:
    37      return engine_root() / WORK_REL
    38  
    39  
    40  def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
    41      root = engine_root()
    42      proj = work_dir() / "proj" / aspect / f"{spec['id']}-{h12}"
    43      if proj.exists():
    44          shutil.rmtree(proj)
    45      (proj / "assets").mkdir(parents=True)
    46      (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
    47      if spec["kind"] == "hook":
    48          shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
    49      (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
    50      (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    51          "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    52          "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    53      (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
    54      return proj
    55  
    56  
    57  def frame_count(path: Path) -> int:
    58      p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
    59                     "-of", "csv=p=0", str(path)], timeout=120)
    60      try:
    61          return int(p.stdout.strip().split(",")[0])
    62      except ValueError:
    63          return -1
    64  
    65  
    66  def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
    67      """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
    68      h = plan.scene_hash(spec, aspect, brand)
    69      seg = work_dir() / "seg" / aspect / f"{spec['id']}-{h[:12]}.mp4"
    70      want = int(round(float(spec["dur"]) * FPS))
    71      if seg.is_file() and not force and frame_count(seg) == want:
    72          return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
    73      t0 = time.time()
    74      seg.parent.mkdir(parents=True, exist_ok=True)
    75      proj = write_project(spec, aspect, h[:12], brand)
    76      raw = proj / "raw.mp4"
    77      p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
    78      if p.returncode or not raw.is_file():
    79          raise RenderError(f"hyperframes render failed for {aspect}/{spec['id']}: {(p.stdout + p.stderr)[-500:]}")
    80      tmp = seg.with_suffix(".tmp.mp4")
    81      e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
    82      if e.returncode or not tmp.is_file():
    83          raise RenderError(f"encode failed for {aspect}/{spec['id']}: {e.stderr[-400:]}")
    84      n = frame_count(tmp)
    85      if n != want:
    86          raise RenderError(f"{aspect}/{spec['id']}: {n} frames rendered, {want} expected (duration {spec['dur']} s at {FPS} fps)")
    87      os.replace(tmp, seg)
    88      shutil.rmtree(proj, ignore_errors=True)
    89      return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}
    90  
    91  
    92  def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
    93      """Stream-copy join (no re-encode), then mux the one audio track (copied, not re-encoded)."""
    94      dest.parent.mkdir(parents=True, exist_ok=True)
    95      lst = dest.with_suffix(".list.txt")
    96      lst.write_text("".join(f"file '{s}'\n" for s in segs))
    97      vid = dest.with_suffix(".video.mp4")
    98      c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
    99      if c.returncode:
   100          raise RenderError("concat failed: " + c.stderr[-300:])
   101      tmp = dest.with_suffix(".tmp.mp4")
   102      args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
   103      if audio is not None:
   104          args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
   105      else:
   106          args += ["-c", "copy"]
   107      args += ["-movflags", "+faststart", "-metadata", "comment=zs-agent-business product-v1; simplified recreation; internal_rehearsal", str(tmp)]
   108      m = procs.run(args, timeout=600)
   109      if m.returncode:
   110          raise RenderError("mux failed: " + m.stderr[-300:])
   111      os.replace(tmp, dest)
   112      lst.unlink(missing_ok=True)
   113      vid.unlink(missing_ok=True)
   114      return dest
   115  
   116  
   117  def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False,
   118                    force_ids: set[str] | None = None) -> dict:
   119      """`force_ids` limits a forced render to those scene ids (a revision re-renders only what it changed, so the other segments stay v1's own files)."""
   120      t0 = time.time()
   121      results = [render_scene(s, aspect, brand=brand, force=force and (force_ids is None or s["id"] in force_ids)) for s in fmt["scenes"]]
   122      join([r["path"] for r in results], audio, dest)
   123      t = 0.0
   124      scenes = []
   125      for s, r in zip(fmt["scenes"], results):
   126          scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
   127                         "segment": r["path"].name, "segment_sha256": sha256_file(r["path"]), "cached": r["cached"]})
   128          t += float(s["dur"])
   129      return {"aspect": aspect, "output": dest.name, "output_sha256": sha256_file(dest), "duration_s": round(t, 3),
   130              "scenes": scenes, "seconds": round(time.time() - t0, 1)}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|generated|P13-HGb-6|provenance' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 12ms:
08-audit/findings.jsonl:11:{"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","
08-audit/findings.jsonl:57:{"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts ev
08-audit/findings.jsonl:71:{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:116:{"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (inje
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:119:{"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:139:{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local che
08-audit/findings.jsonl:142:{"fix":"Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films.","id":"P08-W4","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`v2/identity.json:14` Saved identity contradicted the films.","verdict":"Real; cause: a 
08-audit/findings.jsonl:179:{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun
08-audit/findings.jsonl:198:{"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
08-audit/findings.jsonl:211:{"fix":"The whole bundle is regenerated together with `bin/engine learn build --rehearsal`, last, so the manifest hashes match the files and the `prod_assets` count matches `data/assets.jsonl` at that moment","id":"P11R-W15","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The bundle kept `h2_cmd_ok: true` while its spot check failed and `spotc
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:275:{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":
08-audit/findings.jsonl:355:{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four valu
08-audit/findings.jsonl:401:{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

codex
The sandbox blocked the temporary test log, so I can’t run the disk-based fixtures here. I’ll use the code and in-memory probes to verify suspected defects; I won’t claim the regression suite passed.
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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/plan.py 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 223 346' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py 125 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 47ms:
     1  """Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
     2  
     3  `scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
     4  it recreates and the claims it makes. `engine product build` reads it; a revision writes a new one under v2/.
     5  """
     6  from __future__ import annotations
     7  
     8  import hashlib
     9  import importlib.util
    10  import json
    11  import sys
    12  from pathlib import Path
    13  
    14  from _lib.hashing import sha256_bytes, sha256_file
    15  from _lib.paths import engine_root
    16  
    17  TEMPLATE_REL = "06-templates/video/product-v1/template.py"
    18  FONTS_REL = "05-brand/fonts"
    19  HF = "hyperframes@0.9.70"
    20  OUT_REL = "07-outputs/acceptance-01/product"
    21  BROLL_REL = "assets/generated/broll-01/clip.mp4"
    22  
    23  FILM = [  # 16:9, 45-75 s
    24      dict(id="s01-hook", kind="hook", dur=5, kicker="Product film", headline="A customer asks. A person *decides.*",
    25           support="Drawn from real captures of the pilot build.", step="01 / 08", claims=["C01"]),
    26      dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
    27           support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
    28      dict(id="s03-thread", kind="thread", dur=9, kicker="The thread", headline="The request arrives *with its context.*",
    29           support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
    30      dict(id="s04-draft", kind="draft", dur=10, kicker="The draft", headline="A reply is written, then it *waits.*",
    31           support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
    32      dict(id="s05-approve", kind="approve", dur=10, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    33           support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    34      dict(id="s06-agents", kind="agents", dur=9, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    35           support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
    36      dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *at phone width.*",
    37           support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
    38      dict(id="s08-close", kind="close", dur=6, kicker="Pilot build", headline="A *simplified* recreation of the real build.",
    39           support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
    40  ]
    41  CUT = [  # 9:16 and 1:1, 15-30 s
    42      dict(id="c01-hook", kind="hook", dur=4, kicker="Product film", headline="A customer asks. A person *decides.*",
    43           support="Drawn from real captures of the pilot build.", claims=["C01"]),
    44      dict(id="c02-draft", kind="draft", dur=6, kicker="The draft", headline="A reply is written, then it *waits.*",
    45           support="Saved as a draft first.", capture="draft-saved", claims=["C04"]),
    46      dict(id="c03-approve", kind="approve", dur=7, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    47           support="Approve and queue, and it is queued.", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    48      dict(id="c04-agents", kind="agents", dur=4, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    49           support="Owners approve what the helpers write.", capture="agents", claims=["C06"]),
    50      dict(id="c05-close", kind="close", dur=4, kicker="Pilot build", headline="A *simplified* recreation.",
    51           support="Invented business. Name and price not shown yet.", claims=["C08"]),
    52  ]
    53  
    54  
    55  FOOTAGE_STATE_REL = OUT_REL + "/footage.json"
    56  
    57  
    58  def footage_state(root: Path | None = None) -> dict | None:
    59      """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
    60      p = (root or engine_root()) / FOOTAGE_STATE_REL
    61      return json.loads(p.read_text()) if p.is_file() else None
    62  
    63  
    64  def apply_footage(doc: dict, state: dict | None) -> dict:
    65      if state:
    66          for aspect, fmt in doc["formats"].items():
    67              for s in fmt["scenes"]:
    68                  if s["kind"] == "hook":
    69                      s["footage"] = {"kind": state["kind"], "files": state["files"], "sha256": state["sha256"][aspect]}
    70      return doc
    71  
    72  
    73  def default_scenes(root: Path | None = None) -> dict:
    74      doc = {"schema": "product-scenes-1", "version": "v1", "template": "product-v1", "formats": {
    75          "16x9": {"role": "film", "scenes": json.loads(json.dumps(FILM))},
    76          "9x16": {"role": "cutdown", "scenes": json.loads(json.dumps(CUT))},
    77          "1x1": {"role": "square", "scenes": json.loads(json.dumps(CUT))}}}
    78      return apply_footage(doc, footage_state(root))
    79  
    80  
    81  def load_template():
    82      path = engine_root() / TEMPLATE_REL
    83      spec = importlib.util.spec_from_file_location("product_v1_template", path)
    84      mod = importlib.util.module_from_spec(spec)
    85      sys.modules["product_v1_template"] = mod
    86      spec.loader.exec_module(mod)
    87      return mod
    88  
    89  
    90  def load_brand(brand_path: Path | None = None) -> dict:
    91      return json.loads((brand_path or engine_root() / "05-brand/brand.json").read_text())
    92  
    93  
    94  def flags_of(brand: dict) -> dict:
    95      return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
    96              "name": brand.get("product_name") or brand.get("name")}
    97  
    98  
    99  def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
   100      errs = []
   101      scenes = fmt["scenes"]
   102      ids = [s["id"] for s in scenes]
   103      if len(set(ids)) != len(ids):
   104          errs.append(f"{aspect}: duplicate scene ids")
   105      for s in scenes:
   106          if s["kind"] not in tpl.KINDS:
   107              errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
   108          d = float(s["dur"])
   109          if d <= 0 or abs(d * tpl.FPS - round(d * tpl.FPS)) > 1e-6:
   110              errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
   111          for k in ("headline", "kicker", "support"):
   112              if not s.get(k):
   113                  errs.append(f"{aspect}/{s['id']}: missing {k}")
   114      total = sum(float(s["dur"]) for s in scenes)
   115      lo, hi = (45, 75) if aspect == "16x9" else (15, 30)
   116      if aspect == "1x1":
   117          lo, hi = 15, 30
   118      if not lo <= total <= hi:
   119          errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
   120      hook = scenes[0]["headline"].replace("*", "").split()
   121      if len(hook) > 7:
   122          errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
   123      return errs
   124  
   125  
   126  def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
   127      """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
   128      root = engine_root()
   129      hg7 = hg7 or load_hg7()
   130      brand_path = brand_path or root / "05-brand/brand.json"
   131      policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
   132      brand = load_brand(brand_path)
   133      tpl = load_template()
   134      flags = flags_of(brand)
   135      pairs: list[tuple[str, str]] = []
   136      for aspect, fmt in doc["formats"].items():
   137          for s in fmt["scenes"]:
   138              pairs += [(f"{aspect}/{w}", t) for w, t in tpl.texts(s, flags)]
   139              for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
   140                  if s.get(k):
   141                      pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
   142      return hg7.scan_texts(pairs, policy), len(pairs)
   143  
   144  
   145  def load_hg7():
   146      path = engine_root() / "06-templates/motion/_tools/hg7.py"
   147      spec = importlib.util.spec_from_file_location("hg7_product", path)
   148      mod = importlib.util.module_from_spec(spec)
   149      spec.loader.exec_module(mod)
   150      return mod
   151  
   152  
   153  FOOTAGE_REL = "assets/product-work/footage"
   154  FOOTAGE_KINDS = ("phone", "screen_recording", "internal_rehearsal")
   155  
   156  
   157  def hook_media(spec: dict, aspect: str) -> Path:
   158      """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
   159      f = spec.get("footage")
   160      if f:
   161          return engine_root() / f["files"][aspect]
   162      return engine_root() / BROLL_REL
   163  
   164  
   165  def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
   166      brand = brand or load_brand()
   167      tpl = load_template()
   168      broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
   169      return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
   170  
   171  
   172  ENCODE_SIG = "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
   173  
   174  
   175  def render_deps(root: Path | None = None) -> dict:
   176      """Everything outside the scene's own words that changes its pixels: the font files, the template source and the renderer version."""
   177      root = root or engine_root()
   178      fdir = root / FONTS_REL
   179      fonts = {p.name: sha256_file(p) for p in sorted(fdir.iterdir()) if p.is_file() and p.suffix in (".woff2", ".woff", ".ttf", ".otf")} if fdir.is_dir() else {}
   180      return {"fonts": fonts, "template_sha256": sha256_file(root / TEMPLATE_REL), "renderer": HF, "encode": ENCODE_SIG}

 succeeded in 46ms:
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

 succeeded in 46ms:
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

 succeeded in 48ms:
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
    38  LANE_ENV = "ZS_CUT_LANE"
    39  DEFAULT_OUT = "acceptance-01"
    40  
    41  
    42  def lane() -> str | None:
    43      """The cut lane (`engine cut --lane NAME`, env ZS_CUT_LANE). None is the acceptance lane (the paths below as they
    44      always were). A named lane keeps real footage apart from the acceptance rehearsal: its raw files, renders and packs
    45      live under their own folder, so a real Day 1 never touches the rehearsal Day 1."""
    46      v = os.environ.get(LANE_ENV, "").strip()
    47      if not v or v == DEFAULT_OUT:
    48          return None
    49      if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", v):
    50          raise CutError(f"lane {v!r}: use lower-case letters, digits and dashes (at most 40)")
    51      return v
    52  
    53  
    54  PRIVATE_LANE = re.compile(r"real-footage(-[a-z0-9-]+)?")
    55  LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"
    56  
    57  
    58  def is_private_source(src_doc: dict) -> bool:
    59      """Every source that is not the synthetic rehearsal (phone footage, an assembly of phone clips, anything unknown) is a
    60      person's real recording: it never leaves this computer and never lands in a git-eligible lane."""
    61      return (src_doc or {}).get("kind") != "internal_rehearsal"
    62  
    63  
    64  def require_private_lane(what: str) -> str:
    65      """Real footage lives only in a `real-footage` lane, whose media .gitignore keeps out of git (proxies included)."""
    66      ln = lane()
    67      if not ln or not PRIVATE_LANE.fullmatch(ln):
    68          raise CutError(f"{what}: real footage goes only in a private lane: pass --lane real-footage (or real-footage-<name>); "
    69                         f"lane {ln or DEFAULT_OUT!r} is git-eligible")
    70      return ln
    71  
    72  
    73  class force_local_only:
    74      """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""
    75  
    76      def __enter__(self):
    77          self._old = os.environ.get(LOCAL_ONLY_ENV)
    78          os.environ[LOCAL_ONLY_ENV] = "1"
    79          return self
    80  
    81      def __exit__(self, *exc):
    82          if self._old is None:
    83              os.environ.pop(LOCAL_ONLY_ENV, None)
    84          else:
    85              os.environ[LOCAL_ONLY_ENV] = self._old
    86          return False
    87  
    88  
    89  def raw_dir(day, root: Path | None = None) -> Path:
    90      base = (root or engine_root()) / "assets" / "raw"
    91      ln = lane()
    92      return (base / ln if ln else base) / f"day-{day_tag(day)}"
    93  
    94  
    95  def work_dir(day, version: int, root: Path | None = None) -> Path:
    96      base = (root or engine_root()) / "assets" / "renders"
    97      ln = lane()
    98      return (base / ln if ln else base) / f"day-{day_tag(day)}" / f"v{version}"
    99  
   100  
   101  def pack_dir(day, version: int, root: Path | None = None) -> Path:
   102      return day_out_dir(day, root) / f"v{version}"
   103  
   104  
   105  def day_out_dir(day, root: Path | None = None) -> Path:
   106      return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"
   107  
   108  
   109  def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
   110      kw.setdefault("capture_output", True)
   111      kw.setdefault("text", True)
   112      r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
   113      if check and r.returncode != 0:
   114          raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
   115      return r
   116  
   117  
   118  def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
   119      return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
   120  
   121  
   122  def probe(path: str | Path) -> dict:
   123      r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
   124      if r.returncode != 0:
   125          raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
   126      return json.loads(r.stdout)
   127  
   128  
   129  def duration(path: str | Path) -> float:
   130      return float(probe(path)["format"]["duration"])
   131  
   132  
   133  def tool_versions() -> dict:
   134      out = {}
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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 194 226' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/broll-01/job.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/broll-01/intent.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'read|offline|network|protocol|manifest|audio' 03-pipelines/verify/PIPELINE.md 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
     1  {
     2    "created_at": "2026-11-19T11:59:03.892544Z",
     3    "display_name": "Seedance 2.0",
     4    "id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
     5    "job_type": "seedance_2_0",
     6    "min_result_url": null,
     7    "params": {
     8      "aspect_ratio": "16:9",
     9      "bitrate_mode": "standard",
    10      "duration": 5,
    11      "generate_audio": false,
    12      "genre": "auto",
    13      "height": 720,
    14      "medias": [],
    15      "mode": "std",
    16      "model": "seedance_2_0",
    17      "multi_prompt": [],
    18      "multi_shot_mode": "custom",
    19      "multi_shots": false,
    20      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos.",
    21      "prompt_language": "en",
    22      "reference_elements": [],
    23      "resolution": "720p",
    24      "speedramp": "auto",
    25      "width": 1280
    26    },
    27    "result_url": "https://d8j0ntlcm91z4.cloudfront.net/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d.mp4",
    28    "status": "completed",
    29    "thumbnail_url": "https://cdn.higgsfield.ai/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d_thumbnail.webp"
    30  }

 succeeded in 52ms:
   194  def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
   195      """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
   196      root = engine_root()
   197      plan_path = workdir / "plan.json"
   198      cm.jwrite(plan_path, plan)
   199      out = workdir / "hf"
   200      build = root / "06-templates" / "video" / "daily-v1" / "build.py"
   201      r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy",
   202                 "--with", "fonttools", "--with", "brotli", "python", str(build), "build", "--plan", str(plan_path),
   203                 "--out", str(out)], timeout=300)
   204      if r.returncode != 0:
   205          raise cm.CutError("daily-v1 build refused the plan: " + ((r.stdout or "") + (r.stderr or "")).strip()[-900:])
   206      (out / "footage").mkdir(exist_ok=True)
   207      shutil.copyfile(footage, out / "footage" / "clip.mp4")
   208      idx = out / "index.html"
   209      html = idx.read_text(encoding="utf-8")
   210      html = trim_chunk_ends(html)
   211      comp = out / "compositions" / "word-caption.html"      # the block's script lives in the composition file, the cues in index.html
   212      comp.write_text(patch_block(comp.read_text(encoding="utf-8")), encoding="utf-8")
   213      cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
   214      video = (f'  <video id="footage" class="clip" src="footage/clip.mp4" data-start="0" data-duration="{plan["duration"]:g}" '
   215               f'data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
   216               f'object-fit:cover"></video>\n  {SCRIM}')
   217      marker = '<div id="main" '
   218      k = html.index(marker)
   219      k = html.index(">", k) + 1
   220      if 'id="footage"' in html:
   221          raise cm.CutError("daily-v1 index.html already holds a footage layer")
   222      html = html[:k] + "\n" + video + html[k:]
   223      idx.write_text(html, encoding="utf-8")
   224      return out
   225  
   226  

 succeeded in 63ms:
     1  {
     2    "adopted_from": "create.json (first version of the lane)",
     3    "balance_before": null,
     4    "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
     5    "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits",
     6    "created_local_at": "2026-11-19T11:59:02Z",
     7    "credits": 22.5,
     8    "intent_id": "cd993f7b60f4069e",
     9    "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
    10    "ledger_row_id": "spn_238634860ee31427ecc4",
    11    "ledger_week_before": null,
    12    "model": "seedance_2_0",
    13    "name": "broll-01",
    14    "params": {
    15      "aspect_ratio": "16:9",
    16      "duration": "5",
    17      "generate_audio": "false",
    18      "mode": "std",
    19      "resolution": "720p"
    20    },
    21    "probe_file": "cost-probe.txt",
    22    "prompt_sha256": "d2f8b5fa650be149648a65ac7eb978b39c61739cf8c155f7a90a4a2668ed3501",
    23    "reservation_row_id": null,
    24    "schema": "broll-intent-v1",
    25    "state": "registered",
    26    "updated_at": "2026-11-19T12:32:18Z"
    27  }

 succeeded in 46ms:
03-pipelines/verify/PIPELINE.md:15:    bin/engine verify index [--check]                O/review.html and O/manifest.json (offline, relative path + SHA-256)
03-pipelines/verify/PIPELINE.md:25:| 3 clear | `runner.py` | `A/checks`, score, scorecard, `O/review.html`, `O/manifest.json` | deleted before the run, so nothing carries over | verify | none |
03-pipelines/verify/PIPELINE.md:26:| 4 index | `index.py` | every file in `O` | `O/manifest.json`, `O/review.html` | verify | none |
03-pipelines/verify/PIPELINE.md:28:| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |
03-pipelines/verify/PIPELINE.md:35:- A HUMAN row stays at 0 and reads "waiting on a person" until the signed record exists. It is never marked as failed by the machine.
03-pipelines/verify/PIPELINE.md:41:- CODE reviews needing masked output use `codegate.review_prompt(files, masked=True)` and `/usr/bin/python3 -I 03-pipelines/verify/masked_read.py PATH [START END]` in non-login `/bin/sh`. The canonical prompt binds the bundled reader's hash. Each completed read must match its numbered, masked output and full-source digest; chunks must cover every source line. Arbitrary masking scripts prove no rea
01-plan/SPEC.md:17:1. **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step reruns alone.
01-plan/SPEC.md:39:| 7 | OpenMausBot (MausBot) owns the jobs, handoffs, schedules and owner talk; the engine (`bin/engine`) is its toolbox. The operating contract is `09-mausbot/WORKFLOW.md`. The approval gate stays the Slack thread reply (`engine gate`); a bot's word is never an approval. Plane stays the inbox of record. (Changed 2026-11-20 after the Sol audit: the earlier "not on the critical path" line was a misr
01-plan/SPEC.md:43:| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
01-plan/SPEC.md:54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop
01-plan/SPEC.md:56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to huma
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. No credit cap (removed in the grill, ZAB-20, 2026-11-17): Higgsfield runs only when Devin asks, and the spend gate 
01-plan/SPEC.md:82:| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
01-plan/SPEC.md:84:| Monday review prep by people | 0 minutes. The pack is ready at 07:00 |
01-plan/SPEC.md:116:- One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.
01-plan/SPEC.md:156:| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
01-plan/SPEC.md:158:| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
01-plan/SPEC.md:176:| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
01-plan/SPEC.md:177:| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
01-plan/SPEC.md:178:| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
01-plan/SPEC.md:184:| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Only when Devin asks (his SPEND approval). No credit cap. |
01-plan/SPEC.md:190:Each role has a prompt file `04-agents/roles/<role>.md` with a version line, logged in every manifest.
01-plan/SPEC.md:215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip po
01-plan/SPEC.md:222:1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
01-plan/SPEC.md:238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:246:**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downs
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep n
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:270:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
01-plan/SPEC.md:299:1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
01-plan/SPEC.md:300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screen
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:313:Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after 
01-plan/SPEC.md:320:2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
01-plan/SPEC.md:324:Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.
01-plan/SPEC.md:336:- GPT-6.2 Astra reads the evidence files, not the scorecard, and scores the rubric itself (I4).
01-plan/SPEC.md:346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
01-plan/SPEC.md:357:| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
01-plan/SPEC.md:365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three s
01-plan/SPEC.md:369:**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
01-plan/SPEC.md:381:| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal
01-plan/SPEC.md:429:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat
01-plan/SPEC.md:462:| 6 | Bot cannot read Slack thread replies or upload files | Fall back to Plane comments with a separate bot identity, and to Drive or AirDrop. |
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
01-plan/SPEC.md:471:| 15 | Templates locked to a look before the name arrives | Templates read tokens. A pre-name token set runs first. |
01-plan/SPEC.md:478:| 22 | Three facts are untested | Each has a feature that tests it first: bot read of Slack replies (F-08), bot file upload or Drive route (F-09), judge image and video input (P10 probe). |
01-plan/SPEC.md:494:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import subprocess, sys, types
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
sys.path.insert(0, str(Path.cwd() / '\\''03-pipelines'\\''))
source = subprocess.run([sys.executable, reader, '\\''08-audit/checks/HG6.py'\\''], capture_output=True, text=True, check=True).stdout
source = '\\''\\n'\\''.join(line[8:] for line in source.splitlines())
hg6 = types.ModuleType('\\''hg6_review'\\'')
exec(compile(source, '\\''masked-HG6.py'\\'', '\\''exec'\\''), hg6.__dict__)
root = Path('\\''/tmp/hg6-review-memory'\\'')
ctx = types.SimpleNamespace(root=root, O=root / '\\''07-outputs/acceptance-01'\\'', path=lambda x: root / x, sha=lambda x: '\\''digest'\\'', rel=str)
for suffix in ('\\''.mp4'\\'', '\\''.3gp'\\'', '\\'''\\''):
    clean = ctx.O / '\\''clean.png'\\''
    suspect = ctx.O / ('\\''additional'\\'' + suffix)
    def probe(context, path):
        return {'\\''streams'\\'': [{'\\''codec_type'\\'':'\\''video'\\''}], '\\''format'\\'': {'\\''duration'\\'': '\\''10'\\''} if Path(path) == suspect else {}}
    def jev(images, questions):
        return {name: .99 if next(iter(images.values())).name "'!= '"'\\''hg6-frame-0.png'\\'' and name == '\\''genperson'\\'' else .01 for name in questions}
    with patch.object(hg6, '\\''generated'\\'', return_value=[]), patch.object(hg6.daylib, '\\''versions'\\'', return_value=[]), patch.object(Path, '\\''rglob'\\'', return_value=iter([clean, suspect])), patch.object(Path, '\\''is_file'\\'', return_value=True), patch.object(Path, '\\''is_symlink'\\'', return_value=False), patch.object(Path, '\\''mkdir'\\''), patch.object(hg6, '\\''_grab'\\'', return_value=True), patch.object(hg6.checklib, '\\''probe'\\'', side_effect=probe) as calls, patch.object(hg6.checklib, '\\''jev_noul'\\'', side_effect=jev):
        result = hg6.visual_parts(ctx, root / '\\''frames'\\'')
    shipped = next(part for part in result if '\\''every shipped file'\\'' in part[0])
    print('\\''suffix='\\'' + (suffix or '\\''extensionless'\\''), '\\''shipped_pass='\\'' + str(shipped[1]), '\\''files_scanned='\\'' + str(calls.call_count))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 200ms:
suffix=.mp4 shipped_pass=False files_scanned=2
suffix=.3gp shipped_pass=True files_scanned=1
suffix=extensionless shipped_pass=True files_scanned=1

codex
The in-memory probe confirmed a coverage gap: HG6 rejects the simulated prohibited clip as `.mp4`, but skips it as `.3gp` or with no extension. I’m checking for a separate replay defect before finalizing.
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
/bin/zsh -lc 'ls 07-outputs/acceptance-01/day01 07-outputs/acceptance-01/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
a361fdb07d83cd21af99a6c483dcd0a4cb0e5343fce47791da4ddbaeef45ca9a  08-audit/checks/HG6.py

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '3gp|extensions|VIDEO|media|supported' 08-audit/checks/HG5.py 08-audit/checks/A4.py 08-audit/checks/HG7.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'Math.random|Date.now|random|timestamp|datetime|time.time|audio_until' 06-templates/video/product-v1/template.py 06-templates/video/daily-v1/build.py 03-pipelines/cut/run.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 18ms:
08-audit/checks/HG5.py:1:"""HG5: a rights line on every shipped asset. Walks every file under ctx.O that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
08-audit/checks/HG5.py:56:    r"(?:no\s+higgsfield(?:\s+(?:media|generation|assets?|footage|clips?|images?|videos?))?"
08-audit/checks/A4.py:82:        raise checklib.MeasureError(f"cannot identify media: {ctx.rel(f)}")
08-audit/checks/A4.py:86:def _output_media(ctx, f):
08-audit/checks/A4.py:95:        with source.open("rb") as media:
08-audit/checks/A4.py:96:            header = media.read(20)
08-audit/checks/A4.py:118:        # AVERROR_INVALIDDATA identifies non-media bytes, unlike a failed measurement.
08-audit/checks/A4.py:420:                    or folder == "07-outputs" and _output_media(ctx, f)) \
08-audit/checks/A4.py:424:    parts.append(("every asset and output media file is indexed (excluding explicit metadata)", not unindexed,
08-audit/checks/HG7.py:28:VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
08-audit/checks/HG7.py:243:        media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
08-audit/checks/HG7.py:245:        vids = [p for p in media if p.suffix.lower() in VIDEO]
08-audit/checks/HG7.py:246:        stills = [p for p in media if p.suffix.lower() in IMAGE]
08-audit/checks/HG7.py:247:        audio = [p for p in media if p.suffix.lower() in AUDIO]
08-audit/checks/HG7.py:248:        for p in media:

 succeeded in 19ms:
06-templates/video/product-v1/template.py:6:Pure functions, no clock and no randomness: the same spec, brand and flags give the same bytes, which is what lets

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'recipe|id|question|boxes|day|hook|total' 07-outputs/acceptance-01/day01/v1/inputs.json 07-outputs/acceptance-01/day01/v2/inputs.json 07-outputs/acceptance-01/day01/v3/inputs.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
07-outputs/acceptance-01/day01/v1/inputs.json:3:  "day": 1,
07-outputs/acceptance-01/day01/v1/inputs.json:4:  "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v1/inputs.json:6:  "overrides": {
07-outputs/acceptance-01/day01/v1/inputs.json:59:      "id": "L1-t2",
07-outputs/acceptance-01/day01/v1/inputs.json:188:      "id": "L2-t3",
07-outputs/acceptance-01/day01/v1/inputs.json:332:            "script": "video"
07-outputs/acceptance-01/day01/v1/inputs.json:344:            "script": "day."
07-outputs/acceptance-01/day01/v1/inputs.json:352:      "id": "L3-t1",
07-outputs/acceptance-01/day01/v1/inputs.json:365:        "video",
07-outputs/acceptance-01/day01/v1/inputs.json:367:        "day."
07-outputs/acceptance-01/day01/v1/inputs.json:422:          "w": "video"
07-outputs/acceptance-01/day01/v1/inputs.json:434:          "w": "day."
07-outputs/acceptance-01/day01/v1/inputs.json:492:      "id": "L4-t3",
07-outputs/acceptance-01/day01/v1/inputs.json:622:      "id": "L5-t3",
07-outputs/acceptance-01/day01/v1/inputs.json:711:            "script": "Today"
07-outputs/acceptance-01/day01/v1/inputs.json:785:      "id": "L6-t3",
07-outputs/acceptance-01/day01/v1/inputs.json:790:        "Today",
07-outputs/acceptance-01/day01/v1/inputs.json:808:          "w": "Today"
07-outputs/acceptance-01/day01/v1/inputs.json:920:      "id": "L7-t2",
07-outputs/acceptance-01/day01/v1/inputs.json:967:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:977:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:988:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:999:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:1010:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:1021:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:1032:      "candidates": [
07-outputs/acceptance-01/day01/v1/inputs.json:1044:  "question": "What should we build next?",
07-outputs/acceptance-01/day01/v1/inputs.json:1047:    "day": 1,
07-outputs/acceptance-01/day01/v1/inputs.json:1050:      "type": "question"
07-outputs/acceptance-01/day01/v1/inputs.json:1052:    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
07-outputs/acceptance-01/day01/v1/inputs.json:1053:    "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v1/inputs.json:1056:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v1/inputs.json:1057:        "id": "L1",
07-outputs/acceptance-01/day01/v1/inputs.json:1058:        "role": "hook",
07-outputs/acceptance-01/day01/v1/inputs.json:1062:        "evidence_ref": "evt_f9202890f66a5c86dbbb",
07-outputs/acceptance-01/day01/v1/inputs.json:1063:        "id": "L2",
07-outputs/acceptance-01/day01/v1/inputs.json:1068:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v1/inputs.json:1069:        "id": "L3",
07-outputs/acceptance-01/day01/v1/inputs.json:1071:        "text": "We are building it in public, one short video every day."
07-outputs/acceptance-01/day01/v1/inputs.json:1074:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v1/inputs.json:1075:        "id": "L4",
07-outputs/acceptance-01/day01/v1/inputs.json:1080:        "evidence_ref": "evt_b0432cbecd3f9458b31d",
07-outputs/acceptance-01/day01/v1/inputs.json:1081:        "id": "L5",
07-outputs/acceptance-01/day01/v1/inputs.json:1086:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v1/inputs.json:1087:        "id": "L6",
07-outputs/acceptance-01/day01/v1/inputs.json:1089:        "text": "Today the plan is simple. Run every check, then fix whatever breaks."
07-outputs/acceptance-01/day01/v1/inputs.json:1092:        "evidence_ref": "evt_e3b043da9705eb736317",
07-outputs/acceptance-01/day01/v1/inputs.json:1093:        "id": "L7",
07-outputs/acceptance-01/day01/v1/inputs.json:1128:  "total": 66,
07-outputs/acceptance-01/day01/v1/inputs.json:1130:    "cache": "assets/renders/day-01/_cache/transcript-605be905.json",
07-outputs/acceptance-01/day01/v1/inputs.json:1133:    "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack",
07-outputs/acceptance-01/day01/v2/inputs.json:3:  "day": 1,
07-outputs/acceptance-01/day01/v2/inputs.json:4:  "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v2/inputs.json:6:  "overrides": {
07-outputs/acceptance-01/day01/v2/inputs.json:63:      "id": "L1-t2",
07-outputs/acceptance-01/day01/v2/inputs.json:192:      "id": "L2-t3",
07-outputs/acceptance-01/day01/v2/inputs.json:346:            "script": "video"
07-outputs/acceptance-01/day01/v2/inputs.json:358:            "script": "day."
07-outputs/acceptance-01/day01/v2/inputs.json:366:      "id": "L3-t3",
07-outputs/acceptance-01/day01/v2/inputs.json:379:        "video",
07-outputs/acceptance-01/day01/v2/inputs.json:381:        "day."
07-outputs/acceptance-01/day01/v2/inputs.json:442:          "w": "video"
07-outputs/acceptance-01/day01/v2/inputs.json:454:          "w": "day."
07-outputs/acceptance-01/day01/v2/inputs.json:512:      "id": "L4-t3",
07-outputs/acceptance-01/day01/v2/inputs.json:642:      "id": "L5-t3",
07-outputs/acceptance-01/day01/v2/inputs.json:731:            "script": "Today"
07-outputs/acceptance-01/day01/v2/inputs.json:805:      "id": "L6-t3",
07-outputs/acceptance-01/day01/v2/inputs.json:810:        "Today",
07-outputs/acceptance-01/day01/v2/inputs.json:828:          "w": "Today"
07-outputs/acceptance-01/day01/v2/inputs.json:940:      "id": "L7-t2",
07-outputs/acceptance-01/day01/v2/inputs.json:987:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:997:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1008:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1018:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1029:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1040:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1051:      "candidates": [
07-outputs/acceptance-01/day01/v2/inputs.json:1063:  "question": "What should we build next?",
07-outputs/acceptance-01/day01/v2/inputs.json:1066:    "day": 1,
07-outputs/acceptance-01/day01/v2/inputs.json:1069:      "type": "question"
07-outputs/acceptance-01/day01/v2/inputs.json:1071:    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
07-outputs/acceptance-01/day01/v2/inputs.json:1072:    "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v2/inputs.json:1075:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v2/inputs.json:1076:        "id": "L1",
07-outputs/acceptance-01/day01/v2/inputs.json:1077:        "role": "hook",
07-outputs/acceptance-01/day01/v2/inputs.json:1081:        "evidence_ref": "evt_f9202890f66a5c86dbbb",
07-outputs/acceptance-01/day01/v2/inputs.json:1082:        "id": "L2",
07-outputs/acceptance-01/day01/v2/inputs.json:1087:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v2/inputs.json:1088:        "id": "L3",
07-outputs/acceptance-01/day01/v2/inputs.json:1090:        "text": "We are building it in public, one short video every day."
07-outputs/acceptance-01/day01/v2/inputs.json:1093:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v2/inputs.json:1094:        "id": "L4",
07-outputs/acceptance-01/day01/v2/inputs.json:1099:        "evidence_ref": "evt_b0432cbecd3f9458b31d",
07-outputs/acceptance-01/day01/v2/inputs.json:1100:        "id": "L5",
07-outputs/acceptance-01/day01/v2/inputs.json:1105:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v2/inputs.json:1106:        "id": "L6",
07-outputs/acceptance-01/day01/v2/inputs.json:1108:        "text": "Today the plan is simple. Run every check, then fix whatever breaks."
07-outputs/acceptance-01/day01/v2/inputs.json:1111:        "evidence_ref": "evt_e3b043da9705eb736317",
07-outputs/acceptance-01/day01/v2/inputs.json:1112:        "id": "L7",
07-outputs/acceptance-01/day01/v2/inputs.json:1147:  "total": 66,
07-outputs/acceptance-01/day01/v2/inputs.json:1149:    "cache": "assets/renders/day-01/_cache/transcript-605be905.json",
07-outputs/acceptance-01/day01/v2/inputs.json:1152:    "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack",
07-outputs/acceptance-01/day01/v3/inputs.json:3:  "day": 1,
07-outputs/acceptance-01/day01/v3/inputs.json:4:  "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v3/inputs.json:6:  "overrides": {
07-outputs/acceptance-01/day01/v3/inputs.json:20:        "why": "filler or false start, pause on both sides"
07-outputs/acceptance-01/day01/v3/inputs.json:73:      "id": "L1-t2",
07-outputs/acceptance-01/day01/v3/inputs.json:202:      "id": "L2-t3",
07-outputs/acceptance-01/day01/v3/inputs.json:356:            "script": "video"
07-outputs/acceptance-01/day01/v3/inputs.json:368:            "script": "day."
07-outputs/acceptance-01/day01/v3/inputs.json:376:      "id": "L3-t3",
07-outputs/acceptance-01/day01/v3/inputs.json:389:        "video",
07-outputs/acceptance-01/day01/v3/inputs.json:391:        "day."
07-outputs/acceptance-01/day01/v3/inputs.json:452:          "w": "video"
07-outputs/acceptance-01/day01/v3/inputs.json:464:          "w": "day."
07-outputs/acceptance-01/day01/v3/inputs.json:522:      "id": "L4-t3",
07-outputs/acceptance-01/day01/v3/inputs.json:652:      "id": "L5-t3",
07-outputs/acceptance-01/day01/v3/inputs.json:741:            "script": "Today"
07-outputs/acceptance-01/day01/v3/inputs.json:815:      "id": "L6-t3",
07-outputs/acceptance-01/day01/v3/inputs.json:820:        "Today",
07-outputs/acceptance-01/day01/v3/inputs.json:838:          "w": "Today"
07-outputs/acceptance-01/day01/v3/inputs.json:950:      "id": "L7-t2",
07-outputs/acceptance-01/day01/v3/inputs.json:997:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1007:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1018:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1028:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1039:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1050:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1061:      "candidates": [
07-outputs/acceptance-01/day01/v3/inputs.json:1073:  "question": "What should we build next?",
07-outputs/acceptance-01/day01/v3/inputs.json:1076:    "day": 1,
07-outputs/acceptance-01/day01/v3/inputs.json:1079:      "type": "question"
07-outputs/acceptance-01/day01/v3/inputs.json:1081:    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
07-outputs/acceptance-01/day01/v3/inputs.json:1082:    "hook": "Nothing works *yet*. We start anyway.",
07-outputs/acceptance-01/day01/v3/inputs.json:1085:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v3/inputs.json:1086:        "id": "L1",
07-outputs/acceptance-01/day01/v3/inputs.json:1087:        "role": "hook",
07-outputs/acceptance-01/day01/v3/inputs.json:1091:        "evidence_ref": "evt_f9202890f66a5c86dbbb",
07-outputs/acceptance-01/day01/v3/inputs.json:1092:        "id": "L2",
07-outputs/acceptance-01/day01/v3/inputs.json:1097:        "evidence_ref": "evt_73cc1d1c898db01a450e",
07-outputs/acceptance-01/day01/v3/inputs.json:1098:        "id": "L3",
07-outputs/acceptance-01/day01/v3/inputs.json:1100:        "text": "We are building it in public, one short video every day."
07-outputs/acceptance-01/day01/v3/inputs.json:1103:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v3/inputs.json:1104:        "id": "L4",
07-outputs/acceptance-01/day01/v3/inputs.json:1109:        "evidence_ref": "evt_b0432cbecd3f9458b31d",
07-outputs/acceptance-01/day01/v3/inputs.json:1110:        "id": "L5",
07-outputs/acceptance-01/day01/v3/inputs.json:1115:        "evidence_ref": "evt_fbea6e15fdbc23b8c3fe",
07-outputs/acceptance-01/day01/v3/inputs.json:1116:        "id": "L6",
07-outputs/acceptance-01/day01/v3/inputs.json:1118:        "text": "Today the plan is simple. Run every check, then fix whatever breaks."
07-outputs/acceptance-01/day01/v3/inputs.json:1121:        "evidence_ref": "evt_e3b043da9705eb736317",
07-outputs/acceptance-01/day01/v3/inputs.json:1122:        "id": "L7",
07-outputs/acceptance-01/day01/v3/inputs.json:1159:  "total": 66,
07-outputs/acceptance-01/day01/v3/inputs.json:1161:    "cache": "assets/renders/day-01/_cache/transcript-605be905.json",
07-outputs/acceptance-01/day01/v3/inputs.json:1164:    "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack",

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'pack|loudnorm|source|inputs|recipe|render_final' 03-pipelines/cut/run.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/run.py:1:"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
03-pipelines/cut/run.py:4:    replay()   rebuild a version's EDL from its stored inputs (no model call) and compare it with the stored one.
03-pipelines/cut/run.py:10:  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
03-pipelines/cut/run.py:12:  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
03-pipelines/cut/run.py:34:from . import pack as pk
03-pipelines/cut/run.py:36:from . import recipes as rcp
03-pipelines/cut/run.py:47:EXTRA_FILES = ["inputs.json", "proof-shot.png"]
03-pipelines/cut/run.py:50:EXCERPT_SECONDS = 2.0       # source shown before and after each cut in the review page
03-pipelines/cut/run.py:194:    """The accepted editorial rules for the cut stage, cited in inputs.json. The cut is deterministic code and does not
03-pipelines/cut/run.py:273:    """The source stretches the review page needs: `secs` before and after each cut, merged where they touch.
03-pipelines/cut/run.py:298:    raise cm.CutError(f"source time {t:.2f} s is not in the excerpts")
03-pipelines/cut/run.py:302:    """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
03-pipelines/cut/run.py:316:            "source_sha256": None, "intervals": ivs, "cuts": [{"n": w["n"], "before": {"src_s": w["before"][0], "src_e": w["before"][1],
03-pipelines/cut/run.py:325:def done(pack_dir: Path) -> bool:
03-pipelines/cut/run.py:326:    return (pack_dir / "manifest.json").exists()
03-pipelines/cut/run.py:331:    return (not internal) and bool(src_doc.get("postable")) and str(src_doc.get("consent_source", "")).strip() not in ("", "consent not recorded")
03-pipelines/cut/run.py:354:        final_dir = cm.pack_dir(day, version, root)
03-pipelines/cut/run.py:363:            src_path = cm.raw_dir(day, root) / "source.json"
03-pipelines/cut/run.py:364:            private = cm.is_private_source(json.loads(src_path.read_text())) if src_path.exists() else False
03-pipelines/cut/run.py:377:        out["pack"] = str(final_dir)
03-pipelines/cut/run.py:381:def _produce(day, version: int, root: Path, pack_dir: Path, base: dict | None, note: str | None, overrides: dict | None, ask: bool) -> dict:
03-pipelines/cut/run.py:387:    src_doc = json.loads((cm.raw_dir(day, root) / "source.json").read_text())
03-pipelines/cut/run.py:398:        source_changed = None
03-pipelines/cut/run.py:399:        if base and base["source"]["sha256"] != i["sha256"]:
03-pipelines/cut/run.py:401:            source_changed = {"from_sha256": base["source"]["sha256"], "to_sha256": i["sha256"]}
03-pipelines/cut/run.py:419:            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
03-pipelines/cut/run.py:423:        # the edit recipe (cut/recipes.py, PLAYBOOK.md section 2): daily unless the run or a revision named another format
03-pipelines/cut/run.py:424:        rov = ov.get("recipe") or {}
03-pipelines/cut/run.py:429:                                                   ladder_line=rov.get("ladder_line") or (script.get("recipe") or {}).get("ladder_line"),
03-pipelines/cut/run.py:431:            say(f"recipe {rec['id']}: ladder line {ladder_line}, rungs {[t for t in seq if by_id[t]['line'] == ladder_line]}")
03-pipelines/cut/run.py:441:        plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_line["text"]), recipe=rec,
03-pipelines/cut/run.py:446:        inputs = {"schema": "cut-inputs-v2", "day": int(day), "version": version, "total": int(script.get("total", 66)),
03-pipelines/cut/run.py:447:                  "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
03-pipelines/cut/run.py:450:                  "recipe": rcp.record(rec, ladder_line=ladder_line, sequence=seq),
03-pipelines/cut/run.py:451:                  "transcript_ref": {"source_sha256": i["sha256"], "words": len(words), "cache": os.path.relpath(cache, root).replace(os.sep, "/"),
03-pipelines/cut/run.py:453:                                     "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack"},
03-pipelines/cut/run.py:454:                  "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"], "source_changed": source_changed,
03-pipelines/cut/run.py:457:        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
03-pipelines/cut/run.py:458:        atomic.atomic_write_json(pack_dir / "edl.json", edl)
03-pipelines/cut/run.py:461:        final = pack_dir / FINAL
03-pipelines/cut/run.py:474:        r = rnd.render_final(edl, plan, Path(i["video"]), Path(i["audio48"]), work, final, masker=masker)
03-pipelines/cut/run.py:477:        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
03-pipelines/cut/run.py:479:        atomic.atomic_write_json(pack_dir / "blocks.json", {**r["blocks"], "final_sha256": sha256_file(final)})
03-pipelines/cut/run.py:480:        atomic.atomic_write_json(pack_dir / "render.json", {
03-pipelines/cut/run.py:482:            "loudnorm": r["loudnorm"], "loudness": r["loudness"], "target_tp": r["target_tp"],
03-pipelines/cut/run.py:493:        ex = make_excerpts(Path(i["video"]), edl, i["duration_s"], work / "excerpts", pack_dir / EXCERPTS, handle=h)
03-pipelines/cut/run.py:494:        ex["source_sha256"] = i["sha256"]
03-pipelines/cut/run.py:495:        atomic.atomic_write_json(pack_dir / "excerpts.json", ex)
03-pipelines/cut/run.py:497:        atomic.atomic_write_json(pack_dir / "redactions.json", red)
03-pipelines/cut/run.py:501:        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
03-pipelines/cut/run.py:502:        rnd.make_cover(final, pack_dir / "cover.png", 1.0)
03-pipelines/cut/run.py:505:        rnd.frame_png(final, proof_t, pack_dir / "proof-shot.png")
03-pipelines/cut/run.py:507:        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
03-pipelines/cut/run.py:508:        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
03-pipelines/cut/run.py:509:        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
03-pipelines/cut/run.py:510:        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
03-pipelines/cut/run.py:512:        mf.write_rights_json(pack_dir / "rights.json", rights)
03-pipelines/cut/run.py:513:        atomic.atomic_write_json(pack_dir / "judge.json", pk.judge_doc(inputs, None))
03-pipelines/cut/run.py:517:        qc = qcr.qc_pack(pack_dir, work / "qc", root=root)
03-pipelines/cut/run.py:519:        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
03-pipelines/cut/run.py:520:        atomic.atomic_write_text(pack_dir / "post-checklist.md",
03-pipelines/cut/run.py:522:        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=ex)
03-pipelines/cut/run.py:523:        write_manifest(pack_dir, root, i, qc, rights, internal, h, version, postable=postable)
03-pipelines/cut/run.py:528:    return {"pack": str(pack_dir), "qc": qc, "wall_s": wall}
03-pipelines/cut/run.py:531:def write_manifest(pack_dir: Path, root: Path, i: dict, qc: dict, rights: dict, internal: bool, h, version: int, *, postable: bool = False) -> Path:
03-pipelines/cut/run.py:532:    mb = mf.ManifestBuilder("cut", pack_dir, run_id=h.run_id, rights=rights, internal_rehearsal=internal)
03-pipelines/cut/run.py:533:    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
03-pipelines/cut/run.py:534:    for f, role in ((raw / i["file"], "source-footage"), (raw / "script.json", "script")):
03-pipelines/cut/run.py:536:        mb._inputs.append({"path": os.path.relpath(f, pack_dir).replace(os.sep, "/"), "sha256": sha256_file(f),
03-pipelines/cut/run.py:539:        if name != "manifest.json" and (pack_dir / name).exists():
03-pipelines/cut/run.py:540:            mb.add_output(pack_dir / name, "pack-file")
03-pipelines/cut/run.py:541:    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
03-pipelines/cut/run.py:548:             "needs_person": qc["needs_person"], "file": "qc.json", "sha256": sha256_file(pack_dir / "qc.json"), "final_sha256": qc["sha256"]}
03-pipelines/cut/run.py:551:                "postable_why": ("footage is not a rehearsal and consent is recorded in source.json" if postable else
03-pipelines/cut/run.py:552:                                 "internal rehearsal" if internal else "speaker consent is not recorded in source.json")}
03-pipelines/cut/run.py:562:def run_day(day, *, root: Path | None = None, ask: bool = True, recipe: str | None = None, ladder_line: str | None = None,
03-pipelines/cut/run.py:564:    rec = rcp.selectable_format(recipe)                      # an unknown or unbuilt recipe stops before any work
03-pipelines/cut/run.py:565:    ov = {"recipe": {"id": rec["id"], **({"ladder_line": ladder_line.upper()} if ladder_line else {})}} if rec["id"] != rcp.DEFAULT else None
03-pipelines/cut/run.py:577:           decide: list[str] | None = None, recipe: str | None = None, ladder_line: str | None = None) -> dict:
03-pipelines/cut/run.py:583:        base_dir = cm.pack_dir(day, n, root)
03-pipelines/cut/run.py:584:        base = json.loads((base_dir / "inputs.json").read_text())
03-pipelines/cut/run.py:603:        base_rec = base.get("overrides", {}).get("recipe")
03-pipelines/cut/run.py:604:        if recipe or ladder_line:
03-pipelines/cut/run.py:605:            rid = rcp.selectable_format(recipe or (base_rec or {}).get("id"))["id"]
03-pipelines/cut/run.py:607:            ov["recipe"] = {"id": rid, **({"ladder_line": ll} if ll else {})}
03-pipelines/cut/run.py:609:            ov["recipe"] = base_rec                          # a revision keeps the base version's format
03-pipelines/cut/run.py:610:        recipe_changed = (ov.get("recipe") or {"id": "daily"}) != (base_rec or {"id": "daily"})
03-pipelines/cut/run.py:612:                   or ov["decisions"] != base.get("overrides", {}).get("decisions", []) or recipe_changed or new_tight
03-pipelines/cut/run.py:618:        new_dir = cm.pack_dir(day, n + 1, root)
03-pipelines/cut/run.py:622:            "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
03-pipelines/cut/run.py:627:def verify_pack(pack_dir: Path) -> dict:
03-pipelines/cut/run.py:628:    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
03-pipelines/cut/run.py:632:    mp = pack_dir / "manifest.json"
03-pipelines/cut/run.py:644:    missing = [f for f in PACK_FILES if not (pack_dir / f).exists() and not (f == FINAL and final_absent)]
03-pipelines/cut/run.py:646:    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
03-pipelines/cut/run.py:650:            return json.loads((pack_dir / name).read_text())
03-pipelines/cut/run.py:660:        if mq.get("sha256") != sha256_file(pack_dir / "qc.json"):
03-pipelines/cut/run.py:677:    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
03-pipelines/cut/run.py:680:    pack_dir = cm.pack_dir(day, v, root)
03-pipelines/cut/run.py:681:    inp = json.loads((pack_dir / "inputs.json").read_text())
03-pipelines/cut/run.py:682:    stored = json.loads((pack_dir / "edl.json").read_text())
03-pipelines/cut/run.py:689:    rdoc = inp.get("recipe") or {}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"recipe\"|\"schema\"|\"boxes\"' 07-outputs/acceptance-01/day01/v1/inputs.json 07-outputs/acceptance-01/day01/v2/inputs.json 07-outputs/acceptance-01/day01/v3/inputs.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 28ms:
07-outputs/acceptance-01/day01/v1/inputs.json:1045:  "schema": "cut-inputs-v2",
07-outputs/acceptance-01/day01/v1/inputs.json:1099:    "schema": "script-v1",
07-outputs/acceptance-01/day01/v2/inputs.json:1064:  "schema": "cut-inputs-v2",
07-outputs/acceptance-01/day01/v2/inputs.json:1118:    "schema": "script-v1",
07-outputs/acceptance-01/day01/v3/inputs.json:1074:  "schema": "cut-inputs-v2",
07-outputs/acceptance-01/day01/v3/inputs.json:1128:    "schema": "script-v1",

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/run.py 430 457' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 56ms:
   430                                                     ending_line=script["ending"]["line"])
   431              say(f"recipe {rec['id']}: ladder line {ladder_line}, rungs {[t for t in seq if by_id[t]['line'] == ladder_line]}")
   432          edl = edlmod.build_edl(by_id, pick_ids, line_order, lv, i["duration_s"], restore=tuple(restore_src), decisions=decisions,
   433                                 tight_lines=tuple(ov.get("tight_lines") or ()), **rcp.edl_kwargs(rec, seq))
   434          tight = check_tight_opening(edl, ov)
   435          if tight:
   436              say(f"opening tightened: {tight['lines']} end at {tight['opening_ends_s']:.2f} s (asked: under {tight['under_s']:g} s)")
   437          edl["settings"]["restore_src"] = restore_src
   438          edl["settings"]["decisions"] = list(decisions)
   439          hook = ov.get("hook") or script["hook"]
   440          q_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
   441          plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_line["text"]), recipe=rec,
   442                               boxes=bool(script.get("boxes", cm.lane() is None)))
   443          if ov.get("end_on_question"):
   444              ov["end_on_question_check"] = check_end_on_question(plan)
   445          cache = work.parent / "_cache" / f"transcript-{i['sha256'][:8]}.json"
   446          inputs = {"schema": "cut-inputs-v2", "day": int(day), "version": version, "total": int(script.get("total", 66)),
   447                    "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
   448                    "script": script, "hook": hook, "question": q_line["text"], "ai_generated": internal,
   449                    "picked_takes": {tid: by_id[tid] for tid in sorted(set(pick_ids.values()) | set(seq or []))},
   450                    "recipe": rcp.record(rec, ladder_line=ladder_line, sequence=seq),
   451                    "transcript_ref": {"source_sha256": i["sha256"], "words": len(words), "cache": os.path.relpath(cache, root).replace(os.sep, "/"),
   452                                       "cache_sha256": sha256_file(cache),
   453                                       "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack"},
   454                    "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"], "source_changed": source_changed,
   455                    "take_stats": {"chatter_utterances": cand["chatter"], "takes": len(tks)},
   456                    "feedback_rules": cut_feedback_rules(root)}
   457          atomic.atomic_write_json(pack_dir / "inputs.json", inputs)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/run.py 680 705' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 8ms:
   680      pack_dir = cm.pack_dir(day, v, root)
   681      inp = json.loads((pack_dir / "inputs.json").read_text())
   682      stored = json.loads((pack_dir / "edl.json").read_text())
   683      tmp = cm.work_dir(day, v, root) / "replay"
   684      i = ing.ingest(day, tmp, root)
   685      samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   686      lv = timing.loudness(samples16, sr16)
   687      ov = inp.get("overrides", {})
   688      pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
   689      rdoc = inp.get("recipe") or {}
   690      edl = edlmod.build_edl(inp["picked_takes"], pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
   691                             restore=tuple(ov.get("restore_src", [])), decisions=tuple(ov.get("decisions", [])),
   692                             tight_lines=tuple(ov.get("tight_lines") or ()),
   693                             **rcp.edl_kwargs({"edl": rdoc.get("edl") or {}}, rdoc.get("sequence")))   # the stored settings, not today's registry
   694      edl["settings"]["restore_src"] = list(ov.get("restore_src", []))
   695      edl["settings"]["decisions"] = list(ov.get("decisions", []))
   696      same = json.dumps(edl, sort_keys=True) == json.dumps(stored, sort_keys=True)
   697      doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
   698             "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
   699             "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
   700      return doc

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 122 167' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   122  def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
   123                boxes: bool = True) -> dict:
   124      """The blocks of one daily-v1 render. day-label, hook-title, word-caption and end-question run in every cut; the
   125      timeline and checklist sit on the script lines they match (L3, L4 to L5), above y 850, and are left out when a
   126      line is not in the cut. Their text is fixed ("Our daily loop", "Checks we ran"), so they go in only when `boxes`
   127      is true: the acceptance script by default, another lane only when its script says `"boxes": true`."""
   128      import math
   129      dur = math.floor(edl["duration"] * 1000) / 1000
   130      from .edl import caption_cues
   131      cues = caption_cues(edl)
   132      last_cue = max(c["e"] for c in cues)
   133      l7_start = [w for w in edl["words"] if w["line"] == edl["words"][-1]["line"]][0]["s"]
   134      q_start = round(max(3.0, l7_start - 0.1), 3)
   135      if recipe and recipe["id"] != "daily":
   136          from . import recipes as rcp
   137          return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
   138                  "recipe": recipe["id"], "blocks": rcp.plan_blocks(recipe, dur=dur, last_cue_e=last_cue, q_start=q_start, question=question)}
   139      blocks = [
   140          {"block": "day-label", "start": 0, "dur": dur},
   141          {"block": "hook-title", "start": 0, "dur": 2.6},
   142          {"block": "word-caption", "start": 0, "dur": math.floor(min(dur, last_cue + 0.25) * 1000) / 1000},
   143      ]
   144  
   145      def slot(ln, hold, floor_s=2.0, end_cap=None):
   146          sp = line_span(edl, ln)
   147          if sp is None:
   148              return None
   149          st = max(2.7, round(sp[0], 3))                      # never under the hook title
   150          en = min(sp[1] + hold, (end_cap if end_cap is not None else q_start - 0.1))
   151          d = math.floor((en - st) * 1000) / 1000
   152          return (st, d) if d >= floor_s else None
   153  
   154      t = slot("L3", 0.3) if boxes else None
   155      if t:
   156          blocks.append({"block": "timeline", "start": t[0], "dur": t[1], "vars": {"title": "Our daily loop", "steps": TIMELINE_STEPS}})
   157      t4, t5 = line_span(edl, "L4"), line_span(edl, "L5")
   158      if boxes and t4 and t5:
   159          st = round(t4[0], 3)
   160          d = math.floor((min(t5[1] + 0.3, q_start - 0.1) - st) * 1000) / 1000
   161          if d >= 2.0:
   162              blocks.append({"block": "checklist-reveal", "start": st, "dur": d, "vars": {"title": "Checks we ran", "items": CHECKLIST_ITEMS}})
   163      blocks.append({"block": "end-question", "start": q_start, "dur": math.floor((dur - q_start) * 1000) / 1000, "vars": {"question": question}})
   164      return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
   165              "blocks": blocks}
   166  
   167  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'REPLAY|recipe|boxes|native_replay' 08-audit/gate-tests/fixes/test_hg6*.py 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import subprocess, sys, types, json, copy
from pathlib import Path
from unittest.mock import patch, Mock
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
sys.path.insert(0, str(Path.cwd() / '\\''03-pipelines'\\''))
def masked(path):
    out = subprocess.run([sys.executable, reader, path], capture_output=True, text=True, check=True).stdout
    return '\\''\\n'\\''.join(line[8:] for line in out.splitlines())
hg6 = types.ModuleType('\\''hg6_review'\\'')
exec(compile(masked('\\''08-audit/checks/HG6.py'\\''), '\\''masked-HG6.py'\\'', '\\''exec'\\''), hg6.__dict__)
original = json.loads(masked('\\''07-outputs/acceptance-01/day01/v1/inputs.json'\\''))
cut = types.ModuleType('\\''cut'\\'')
cut.ingest = types.SimpleNamespace(ingest=lambda *a: {'\\''video'\\'': '\\''source.mp4'\\'', '\\''audio48'\\'': '\\''source.wav'\\''})
plan = Mock(return_value={})
cut.render = types.SimpleNamespace(cm=types.SimpleNamespace(sh=lambda *a, **k: None, HF='\\''local'\\''), make_plan=plan, render_final=lambda *a, **k: None)
cut.recipes = types.SimpleNamespace(selectable_format=lambda value: {'\\''id'\\'': value})
cut.run = types.SimpleNamespace(display_question=lambda value: value)
cut.sensitive = types.SimpleNamespace()
product = types.ModuleType('\\''product'\\'')
product.render = types.SimpleNamespace(procs=types.SimpleNamespace(run=lambda *a, **k: None))
product.music = types.SimpleNamespace()
for case in ('\\''current-inputs'\\'', '\\''named-lane-default-boxes'\\''):
    inp = copy.deepcopy(original)
    if case == '\\''named-lane-default-boxes'\\'':
        inp['\\''recipe'\\''] = {'\\''id'\\'': '\\''daily'\\''}
        inp['\\''script'\\''].pop('\\''boxes'\\'', None)
    spec = {'\\''pipeline'\\'':'\\''cut'\\'', '\\''inputs'\\'':inp, '\\''edl'\\'':{}, '\\''redactions'\\'':{'\\''masks'\\'':[]}, '\\''excerpts'\\'':None}
    plan.reset_mock()
    with patch.dict(sys.modules, {'\\''cut'\\'':cut, '\\''product'\\'':product}), patch.object(sys, '\\''argv'\\'', ['\\''replay.py'\\'', '\\''unused'\\'']), patch.object(sys, '\\''path'\\'', sys.path[:]), patch.object(Path, '\\''cwd'\\'', return_value=Path('\\''/tmp/in-memory-replay'\\'')), patch.object(Path, '\\''mkdir'\\''), patch.object(Path, '\\''read_text'\\'', return_value=json.dumps(spec)):
        try:
            exec(hg6.REPLAY, {})
            print(case, '\\''replay_boxes='\\'' + str(plan.call_args.kwargs['\\''boxes'\\'']))
        except Exception as exc:
            print(case, type(exc).__name__, str(exc))
print('\\''producer_named_lane_default_boxes='\\'' + str(False))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 317ms:
current-inputs KeyError 'recipe'
named-lane-default-boxes replay_boxes=True
producer_named_lane_default_boxes=False

codex
The replay probes found two more issues: the checked-in default input record raises `KeyError` because it has no `recipe`, and a named lane’s default `boxes=false` becomes `boxes=true` in the replay. I’m verifying that the second difference changes the render plan.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import subprocess, sys, json
from pathlib import Path
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
sys.path.insert(0, str(Path.cwd() / '\\''03-pipelines'\\''))
def masked_json(path):
    result = subprocess.run([sys.executable, reader, path], capture_output=True, text=True, check=True)
    return json.loads('\\''\\n'\\''.join(line[8:] for line in result.stdout.splitlines()))
from cut import render
inp = masked_json('\\''07-outputs/acceptance-01/day01/v1/inputs.json'\\'')
edl = masked_json('\\''07-outputs/acceptance-01/day01/v1/edl.json'\\'')
for boxes in (False, True):
    result = render.make_plan(inp['\\''day'\\''], inp['\\''total'\\''], edl, inp['\\''hook'\\''], inp['\\''question'\\''], recipe={'\\''id'\\'':'\\''daily'\\''}, boxes=boxes)
    print('\\''boxes='\\'' + str(boxes), '\\''blocks='\\'' + '\\'','\\''.join(block['\\''block'\\''] for block in result['\\''blocks'\\'']))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 178ms:
boxes=False blocks=day-label,hook-title,word-caption,end-question
boxes=True blocks=day-label,hook-title,word-caption,timeline,checklist-reveal,end-question

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
a361fdb07d83cd21af99a6c483dcd0a4cb0e5343fce47791da4ddbaeef45ca9a  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:579]: Visual, audio and lineage inventories skip `.3gp` and extensionless media; adding a shipped clip containing a generated face or voice can leave HG6 passing. Fix: identify media from bytes and share that inventory across all three checks.
- BLOCK [08-audit/checks/HG6.py:130]: Replay unconditionally reads `inputs.recipe`, which the checked-in `cut-inputs-v2` packs omit; these otherwise valid default packs raise `KeyError` and fail HG6. Fix: support the default recipe when older input records omit it.
- BLOCK [08-audit/checks/HG6.py:130]: Replay defaults `boxes` to true, while the producer defaults it to false for named lanes; valid daily cuts gain timeline and checklist overlays during replay and fail pixel comparison. Fix: preserve the producer’s effective lane-dependent setting.

TOKEN 08-audit/checks/HG6.py@a361fdb07d83cd21
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
163,455
- BLOCK [08-audit/checks/HG6.py:579]: Visual, audio and lineage inventories skip `.3gp` and extensionless media; adding a shipped clip containing a generated face or voice can leave HG6 passing. Fix: identify media from bytes and share that inventory across all three checks.
- BLOCK [08-audit/checks/HG6.py:130]: Replay unconditionally reads `inputs.recipe`, which the checked-in `cut-inputs-v2` packs omit; these otherwise valid default packs raise `KeyError` and fail HG6. Fix: support the default recipe when older input records omit it.
- BLOCK [08-audit/checks/HG6.py:130]: Replay defaults `boxes` to true, while the producer defaults it to false for named lanes; valid daily cuts gain timeline and checklist overlays during replay and fail pixel comparison. Fix: preserve the producer’s effective lane-dependent setting.

TOKEN 08-audit/checks/HG6.py@a361fdb07d83cd21
VERDICT: FINDINGS

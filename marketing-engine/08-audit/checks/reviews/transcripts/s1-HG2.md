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
session id: 01a1f6a2-5866-7de3-8de9-97a8e6ff0474
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG2.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll review HG2 against the rubric and framework, check the tracked findings, and verify any new defect. I’ll use the masking reader for repository content.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/checks/HG2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """HG2: one changed byte voids an approval; a bot-authored approval is refused. The mutation and identity suites,
     2  the check's own direct negative probe against a temp gate root, and the tripwire sinks at zero (read from their logs)."""
     3  import json
     4  
     5  from verify import checklib
     6  
     7  # Runs in a temp engine root (gatelib.GateCase); prints one JSON object of case -> refused-as-expected.
     8  PROBE = r'''
     9  import json
    10  from datetime import timedelta
    11  from gate import envelope as E
    12  from gatelib import GateCase, iso
    13  
    14  out = {}
    15  
    16  
    17  def case(name, fn):
    18      t = GateCase("run")
    19      t.setUp()
    20      try:
    21          out[name] = bool(fn(t))
    22      except Exception as exc:
    23          out[name] = False
    24          out[name + ".error"] = f"{type(exc).__name__}: {exc}"[:200]
    25      finally:
    26          t.doCleanups()
    27  
    28  
    29  def mutated(t, mut, action="handoff", base=None):
    30      req = base(t) if base else t.request()
    31      en, _c, _s = t.approved(req, action)
    32      if not t.authorize(en).allowed:
    33          return False
    34      new = mut(t, req)
    35      res = t.run_action(new, action, execute=True)
    36      return (not t.authorize(t.env(new, action)).allowed and not res["decision"]["allowed"]
    37              and res["receipt"] is None and t.writes(action) == 0)
    38  
    39  
    40  def flip(t, req):
    41      v = t.media / "video.mp4"
    42      raw = bytearray(v.read_bytes())
    43      raw[20] ^= 1
    44      v.write_bytes(bytes(raw))
    45      return req
    46  
    47  
    48  def cap(t, req):
    49      r = json.loads(json.dumps(req)); r["payload"]["caption"] += "!"; return r
    50  
    51  
    52  def acct(t, req):
    53      r = json.loads(json.dumps(req)); r["account"] = r["account"] + "x"; return r
    54  
    55  
    56  def win(t, req):
    57      r = json.loads(json.dumps(req)); r["window"]["not_after"] = iso(t.t0 + timedelta(hours=49)); return r
    58  
    59  
    60  def rcpt(t, req):
    61      r = json.loads(json.dumps(req)); r["recipients"] = r["recipients"][:-1] + [r["recipients"][-1] + "x"]; return r
    62  
    63  
    64  case("media", lambda t: mutated(t, flip))
    65  case("caption", lambda t: mutated(t, cap))
    66  case("account", lambda t: mutated(t, acct))
    67  case("window", lambda t: mutated(t, win))
    68  case("recipient", lambda t: mutated(t, rcpt, "send", base=lambda t: t.send_request()))
    69  
    70  
    71  def bot(t):
    72      en = t.env(); card = t.register(en); sh = E.short(E.digest(en))
    73      r = t.decide(card, t.reply(card, f"approve {sh}", bot_id="B0PROBE1"))
    74      r2 = t.decide(card, t.reply(card, f"approve {sh}", subtype="bot_message"))
    75      return r["status"] == "refused" and r2["status"] == "refused" and not t.authorize(en).allowed
    76  
    77  
    78  case("bot", bot)
    79  
    80  
    81  def control(t):
    82      en, _c, _s = t.approved()
    83      return t.authorize(en).allowed
    84  
    85  
    86  case("control", control)
    87  print(json.dumps(out))
    88  '''
    89  
    90  B2_NEEDED = ("test_each_changed_value_is_refused_and_writes_nothing", "test_changed_media_byte_is_refused",
    91               "test_changed_recipient_voids_a_send_approval")
    92  B3_NEEDED = ("test_message_with_bot_id_is_refused_even_from_a_listed_user", "test_bot_message_subtype_is_refused",
    93               "test_bot_reply_is_audited_as_a_refusal")
    94  B4_NEEDED = ("test_second_use_of_one_approval_is_refused", "test_concurrent_sends_give_exactly_one_receipt",
    95               "test_wrong_destination_through_the_action_writes_nothing")
    96  TRIPWIRES = ("post", "client_write", "vendor_call")
    97  
    98  
    99  def run(ctx):
   100      parts = []
   101      for name, rel, n, needed in (
   102              ("pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", 15, B2_NEEDED),
   103              ("pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", 10, B3_NEEDED),
   104              ("pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", 10, B4_NEEDED)):
   105          # pytest_part runs with -rA, requires every named test to have PASSED and no test to be skipped, deselected or errored
   106          parts.append(checklib.pytest_part(ctx, name, rel, min_tests=n, require=needed))
   107      # the check's own negative probe: one byte or value changed per field, and bot-authored replies
   108      tmp = checklib.tempdir("hg2-")
   109      try:
   110          (tmp / "probe.py").write_text(PROBE, encoding="utf-8")
   111          pp = f"{ctx.root / '03-pipelines'}:{ctx.root / '08-audit' / 'gate-tests'}"
   112          pr = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", str(tmp / "probe.py")], cwd=tmp,
   113                      env={"PYTHONPATH": pp}, cache=False, timeout=300)
   114      finally:
   115          checklib.rmtree(tmp)
   116      pj = checklib.cmd_json(pr)
   117      want = ("media", "caption", "account", "recipient", "window", "bot", "control")
   118      parts.append(("own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; "
   119                    "the unchanged approval still passes", pr.rc == 0 and all(pj.get(k) is True for k in want),
   120                    f"exit {pr.rc}; " + ", ".join(f"{k}={pj.get(k)}" for k in want)))
   121      # the tripwire sinks (post, client_write, vendor_call) hold zero writes, read from their own log bytes
   122      counts = {}
   123      for mode in ("live", "rehearsal"):
   124          for k in TRIPWIRES:
   125              t = ctx.text(f"data/_sinks/{mode}/{k}.log")
   126              counts[f"{mode}/{k}"] = sum(1 for ln in t.splitlines() if ln.strip())
   127      agree = True
   128      regs = [r for r in ctx.jsonl("data/audit.jsonl") if r.get("action") == "request.registered"]
   129      if regs:
   130          st = checklib.cmd_json(ctx.engine("gate", "status", str((regs[-1].get("detail") or {}).get("digest", ""))[:12], cache=False))
   131          sc = st.get("sink_counts") or {}
   132          agree = all(sc.get(k) == counts[f"live/{k}"] for k in TRIPWIRES)
   133      parts.append(("every tripwire sink (post, client_write, vendor_call) holds zero writes" + (" and gate status agrees" if regs else ""),
   134                    not any(counts.values()) and agree, json.dumps(counts)))
   135      return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/../using-superpowers/../../../../../../../../no-such-file' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3: can't open file '/Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/../using-superpowers/../../../../../../../../no-such-file': [Errno 2] No such file or directory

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
/bin/zsh -lc 'ls -la 03-pipelines/verify 08-audit/gate-tests 08-audit/gate-tests/b2 08-audit/gate-tests/b3 08-audit/gate-tests/b4' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

08-audit/gate-tests/b2:
total 24
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 03:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  9174 Nov 19 03:21 test_b2_digest_binding.py

08-audit/gate-tests/b3:
total 48
drwxr-xr-x@  5 zero-suminc.  staff    160 Nov 19 03:22 .
drwxr-xr-x@ 12 zero-suminc.  staff    384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 14:00 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3987 Nov 19 13:55 test_b3_carrier_result.py
-rw-r--r--@  1 zero-suminc.  staff  19403 Nov 19 03:37 test_b3_identity.py

08-audit/gate-tests/b4:
total 40
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:22 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   903 Nov 19 03:22 _worker.py
-rw-r--r--@  1 zero-suminc.  staff  3220 Nov 19 03:22 test_b4_concurrency.py
-rw-r--r--@  1 zero-suminc.  staff  8888 Nov 19 03:22 test_b4_lifecycle.py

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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG2|HG-?2|HG2.py|gate-tests/b[234]|tripwire' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
01-plan/RUBRIC.md:50:| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
01-plan/RUBRIC.md:158:| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
08-audit/findings.jsonl:297:{"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:446:{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:448:{"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false",
08-audit/findings.jsonl:449:{"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"f
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"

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

codex
I’m using the verification-before-completion skill to check each candidate finding against the code. HG2’s direct probe covers the required fields; I’m checking the helper behavior and test dependencies next.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/gatelib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/checklib.py 1 260' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/findings.jsonl 440 451' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
     2  from __future__ import annotations
     3  
     4  import copy
     5  import json
     6  import shutil
     7  import tempfile
     8  import time
     9  import unittest
    10  from datetime import datetime, timedelta, timezone
    11  from pathlib import Path
    12  
    13  from _lib import paths
    14  from _lib.data import Store
    15  from gate import actions, core, envelope as E, identity, ledger, sinks
    16  
    17  REAL = paths.DEFAULT_ROOT
    18  CHANNEL = "C0CGC45FS2E"
    19  DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"
    20  
    21  
    22  def iso(dt: datetime) -> str:
    23      return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    24  
    25  
    26  def now() -> datetime:
    27      return datetime.now(timezone.utc)
    28  
    29  
    30  def slack_ts(dt: datetime, n: int = 0) -> str:
    31      return f"{dt.timestamp():.0f}.{n:06d}"
    32  
    33  
    34  class GateCase(unittest.TestCase):
    35      """Each test gets an empty engine root with the real budget.json and a people.json that has test Slack IDs."""
    36  
    37      def setUp(self) -> None:
    38          self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
    39          self.addCleanup(self._tmp.cleanup)
    40          self.root = Path(self._tmp.name).resolve()
    41          (self.root / "02-stack").mkdir()
    42          (self.root / "05-brand").mkdir()
    43          shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
    44          self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
    45          for p in self.people["people"]:
    46              if p["id"] == "alex":
    47                  p["slack_user_id"] = ALEX
    48              if p["id"] == "meagan":
    49                  p["slack_user_id"] = MEAGAN
    50          self.write_people()
    51          self.store = Store(self.root)
    52          self.store.ensure_files()
    53          self.media = self.root / "media"
    54          self.media.mkdir()
    55          (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
    56          (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
    57          self.t0 = now()
    58          self.card_n = 0
    59  
    60      # ---- files ----
    61      def write_people(self) -> None:
    62          (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")
    63  
    64      def load_people(self) -> dict:
    65          return identity.load(self.root)
    66  
    67      def request(self, **over) -> dict:
    68          req = {
    69              "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
    70              "audience": "public", "destination": "instagram:@zsagent",
    71              "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
    72                          "music_label": "none", "url": "https://example.test/day1"},
    73              "files": [{"role": "video", "path": str(self.media / "video.mp4")},
    74                        {"role": "cover", "path": str(self.media / "cover.png")}],
    75              "recipients": [],
    76              "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
    77          }
    78          for k, v in over.items():
    79              if k == "payload":
    80                  req["payload"] = {**req["payload"], **v}
    81              else:
    82                  req[k] = v
    83          return copy.deepcopy(req)
    84  
    85      def send_request(self, **over) -> dict:
    86          base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
    87                      audience="warm list", destination="mail:warm-list-1",
    88                      payload={"caption": None, "commitment": "Reply to book a call"},
    89                      files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
    90                      recipients=["ref:warm-1", "ref:warm-2"])
    91          (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
    92          base["payload"] = {"commitment": "Reply to book a call"}
    93          base.update(over)
    94          return self.request(**base)
    95  
    96      # ---- registry and cards ----
    97      def env(self, req: dict | None = None, action: str = "handoff") -> dict:
    98          return E.build(req or self.request(), action=action)
    99  
   100      def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
   101          """Register the envelope and bind a review card. Returns the card ts."""
   102          d = E.digest(env)
   103          ledger.register(self.store, env, rehearsal=rehearsal)
   104          self.card_n += 1
   105          ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
   106          if card:
   107              ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
   108          return ts
   109  
   110      def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
   111          at = at or (self.t0 - timedelta(minutes=10))
   112          msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
   113          msg.update(extra)
   114          return msg
   115  
   116      def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
   117                 thread_ts: str | None = None, now_: datetime | None = None) -> dict:
   118          return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
   119                                        channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
   120                                        now=now_ or self.t0)
   121  
   122      def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
   123                   at: datetime | None = None) -> tuple[dict, str, str]:
   124          """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
   125          env = self.env(req, action)
   126          card = self.register(env)
   127          sh = E.short(E.digest(env))
   128          r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
   129          self.assertEqual(r["status"], "recorded", r)
   130          return env, card, sh
   131  
   132      def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
   133          return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
   134                                consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)
   135  
   136      def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
   137          kw.setdefault("rehearsal", True)
   138          kw.setdefault("now", self.t0)
   139          return actions.run(self.store, req, action=action, people=self.load_people(), **kw)
   140  
   141      def writes(self, kind: str, rehearsal: bool = True) -> int:
   142          return sinks.count(self.store, kind, rehearsal=rehearsal)
   143  
   144      def decisions(self, rehearsal: bool = True) -> list[dict]:
   145          return ledger.audit_rows(self.store, rehearsal, "gate.decision")

 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 1 300' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc 'ls -la 03-pipelines/gate data/_sinks data/_sinks/live data/_sinks/rehearsal' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: data/_sinks/rehearsal: No such file or directory
03-pipelines/gate:
total 320
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 03:15 .
drwxr-xr-x@ 25 zero-suminc.  staff    800 Nov 19 09:03 ..
-rw-r--r--@  1 zero-suminc.  staff   3866 Nov 19 03:14 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff     93 Nov 19 03:11 __init__.py
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 13:54 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   4405 Nov 19 03:12 actions.py
-rw-r--r--@  1 zero-suminc.  staff   8437 Nov 19 03:32 carrier_probe.py
-rw-r--r--@  1 zero-suminc.  staff   5263 Nov 19 03:32 carriers.py
-rw-r--r--@  1 zero-suminc.  staff  11375 Nov 19 03:32 cli.py
-rw-r--r--@  1 zero-suminc.  staff  13943 Nov 19 03:32 core.py
-rw-r--r--@  1 zero-suminc.  staff   8499 Nov 19 03:31 envelope.py
-rw-r--r--@  1 zero-suminc.  staff   3128 Nov 19 14:00 forbidden.json
-rw-r--r--@  1 zero-suminc.  staff   6322 Nov 19 03:06 identity.py
-rw-r--r--@  1 zero-suminc.  staff  21031 Nov 19 03:31 ledger.py
-rw-r--r--@  1 zero-suminc.  staff   2743 Nov 19 04:57 runner.py
-rw-r--r--@  1 zero-suminc.  staff  14822 Nov 19 13:54 scan.py
-rw-r--r--@  1 zero-suminc.  staff   8356 Nov 19 03:33 sinks.py
-rw-r--r--@  1 zero-suminc.  staff   2496 Nov 19 03:12 slack_read.py
-rw-r--r--@  1 zero-suminc.  staff   9444 Nov 19 03:33 spend.py

data/_sinks:
total 0
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 04:02 .
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 16:50 ..
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 04:02 live

data/_sinks/live:
total 8
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 04:02 .
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 04:02 ..
-rw-r--r--@ 1 zero-suminc.  staff  200 Nov 19 04:02 spend.log

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b3/test_b3_carrier_result.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b2/test_b2_digest_binding.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """B3: the carrier test result is written to 08-audit/gate-tests/carrier.json and the gate matches what it found."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import unittest
     6  from pathlib import Path
     7  
     8  from _lib import paths
     9  from gate import identity
    10  
    11  CARRIER = paths.DEFAULT_ROOT / "08-audit" / "gate-tests" / "carrier.json"
    12  
    13  
    14  class CarrierResult(unittest.TestCase):
    15      @classmethod
    16      def setUpClass(cls):
    17          assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
    18          cls.res = json.loads(CARRIER.read_text())
    19          cls.people = identity.load()
    20  
    21      def test_the_file_answers_the_two_questions(self):
    22          self.assertEqual(self.res["schema"], "zs-carrier-test/1")
    23          self.assertIn("slack", self.res)
    24          self.assertIn("plane_comment", self.res)
    25          self.assertIn("carriers", self.res)
    26          self.assertTrue(self.res["decision"])
    27  
    28      def test_the_bot_can_read_thread_replies(self):
    29          s = self.res["slack"]
    30          self.assertTrue(s["can_read_private_thread_replies_scope"])
    31          self.assertTrue(s["bot_can_read_replies"])
    32          self.assertGreaterEqual(s["replies_read"], 1)
    33  
    34      def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
    35          s = self.res["slack"]
    36          self.assertTrue(s["bot_reply_refused_by_gate"])
    37          bot = [r for r in s["replies"] if r["has_bot_id"]]
    38          self.assertTrue(bot)
    39          for r in bot:
    40              self.assertFalse(r["gate_accepts_as_human"])
    41              self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])
    42  
    43      def test_the_bot_cannot_post_files_or_look_up_users(self):
    44          self.assertFalse(self.res["slack"]["has_files_write"])
    45          self.assertFalse(self.res["slack"]["has_users_read"])
    46  
    47      def expected(self, carrier: str) -> str:
    48          """open or closed, read from 05-brand/people.json (the gate's own source), never written in this test."""
    49          ok, _why = identity.carrier_status(self.people, carrier)
    50          return "open" if ok else "closed"
    51  
    52      def test_plane_comment_state_follows_people_json_and_the_probe(self):
    53          p = self.res["plane_comment"]
    54          want = self.expected("plane_comment")
    55          self.assertEqual(p["carrier"], want)
    56          self.assertEqual(self.res["carriers"]["plane_comment"], want)
    57          ids = {x["id"] for x in self.people["people"]}
    58          if want == "closed":
    59              self.assertTrue(self.people["carriers"]["plane_comment"].get("reason"), "a closed carrier states why in people.json")
    60              # closed because the only key on this machine belongs to a listed person, or no agent has a key of its own
    61              self.assertTrue(p["is_allowlisted_person"] in ids or p["agent_users_with_own_key"] == 0, p)
    62          else:
    63              self.assertIsNone(p["is_allowlisted_person"])
    64              self.assertGreaterEqual(p["agent_users_with_own_key"], 1)
    65  
    66      def test_people_json_matches_the_finding(self):
    67          for name in ("slack_thread", "plane_comment"):
    68              ok, why = identity.carrier_status(self.people, name)
    69              self.assertEqual(self.res["carriers"][name], "open" if ok else "closed", name)
    70              if not ok:
    71                  self.assertIn("closed", why)
    72          if self.expected("slack_thread") == "open":
    73              self.assertIn(self.res["slack"]["channel"], self.people["carriers"]["slack_thread"]["channel_ids"])
    74  
    75      def test_the_human_part_is_a_clear_placeholder_or_received(self):
    76          h = self.res["human_reply"]
    77          self.assertIn(h["status"], ("pending", "received"))
    78          if h["status"] == "pending":
    79              self.assertIn("replies `approve`", h["needed"])
    80              self.assertIn("Alex and Meagan", h["also_needed"])
    81  
    82      def test_the_file_holds_no_secret(self):
    83          text = CARRIER.read_text()
    84          for needle in ("xoxb-", "xoxp-", "plane_api_", "Bearer "):
    85              self.assertNotIn(needle, text)
    86          self.assertNotIn("api_key", text.lower().replace("agent_users_with_own_key", ""))

 succeeded in 0ms:
     1  """B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
     2  voids it, and a v1 approval fails on v2."""
     3  from __future__ import annotations
     4  
     5  from datetime import timedelta
     6  
     7  from gate import envelope as E, ledger, sinks
     8  from gatelib import GateCase, iso
     9  
    10  
    11  class DigestShape(GateCase):
    12      def test_digest_is_64_hex_stored_and_12_shown(self):
    13          env = self.env()
    14          d = E.digest(env)
    15          self.assertRegex(d, r"^[0-9a-f]{64}$")
    16          self.assertEqual(E.short(d), d[:12])
    17          self.register(env)
    18          reg = ledger.latest_registration(self.store, env["target_ref"], True)
    19          self.assertEqual(reg["detail"]["digest"], d)
    20          self.assertEqual(reg["detail"]["short"], d[:12])
    21  
    22      def test_digest_ignores_key_order_and_file_order(self):
    23          a = self.request()
    24          b = self.request()
    25          b["payload"] = dict(reversed(list(b["payload"].items())))
    26          b["files"] = list(reversed(b["files"]))
    27          b = dict(reversed(list(b.items())))
    28          self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))
    29  
    30      def test_digest_is_computed_from_file_bytes_not_names(self):
    31          a = E.digest(self.env())
    32          copy = self.media / "renamed.mp4"
    33          copy.write_bytes((self.media / "video.mp4").read_bytes())
    34          req = self.request(files=[{"role": "video", "path": str(copy)},
    35                                    {"role": "cover", "path": str(self.media / "cover.png")}])
    36          self.assertEqual(a, E.digest(self.env(req)))
    37  
    38      def test_a_typed_digest_is_never_trusted(self):
    39          env = self.env()
    40          card = self.register(env)
    41          r = self.decide(card, self.reply(card, "approve " + "0" * 12))
    42          self.assertEqual(r["status"], "refused")
    43          self.assertIn("no registered request", r["reason"])
    44          self.assertFalse(self.authorize(env).allowed)
    45  
    46  
    47  class ChangedInputVoidsApproval(GateCase):
    48      """Each mutation below changes one bound value. The original approval must not carry over."""
    49  
    50      def mutations(self) -> dict[str, dict]:
    51          return {
    52              "caption": dict(payload={"caption": "Day 1: what we built today!"}),
    53              "crop": dict(payload={"crop": "1:1"}),
    54              "ai_label": dict(payload={"ai_label": "none"}),
    55              "music_label": dict(payload={"music_label": "licensed track"}),
    56              "url": dict(payload={"url": "https://example.test/day1?x=1"}),
    57              "account": dict(account="@someone_else"),
    58              "destination": dict(destination="instagram:@someone_else"),
    59              "audience": dict(audience="warm list"),
    60              "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
    61                                     "not_after": iso(self.t0 + timedelta(hours=49))}),
    62          }
    63  
    64      def test_each_changed_value_is_refused_and_writes_nothing(self):
    65          for name, mut in self.mutations().items():
    66              with self.subTest(changed=name):
    67                  env, _card, _sh = self.approved()
    68                  self.assertTrue(self.authorize(env).allowed)
    69                  new = self.request(**mut)
    70                  env2 = self.env(new)
    71                  self.assertNotEqual(E.digest(env), E.digest(env2))
    72                  d = self.authorize(env2)
    73                  self.assertFalse(d.allowed, name)
    74                  self.assertTrue(d.changed, d.reasons)
    75                  self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
    76                  res = self.run_action(new, execute=True)
    77                  self.assertFalse(res["decision"]["allowed"], name)
    78                  self.assertIsNone(res["receipt"])
    79                  self.assertEqual(self.writes("handoff"), 0)
    80                  self.setUp()                          # fresh root for the next mutation
    81  
    82      def test_changed_media_byte_is_refused(self):
    83          env, _card, _sh = self.approved()
    84          video = self.media / "video.mp4"
    85          raw = bytearray(video.read_bytes())
    86          raw[20] ^= 0x01                                 # one bit
    87          video.write_bytes(bytes(raw))
    88          res = self.run_action(self.request(), execute=True)
    89          self.assertFalse(res["decision"]["allowed"])
    90          self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
    91                          res["decision"]["reasons"])
    92          self.assertEqual(self.writes("handoff"), 0)
    93  
    94      def test_swapped_cover_is_refused(self):
    95          self.approved()
    96          (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
    97          res = self.run_action(self.request(), execute=True)
    98          self.assertFalse(res["decision"]["allowed"])
    99          self.assertEqual(self.writes("handoff"), 0)
   100  
   101      def test_extra_file_is_refused(self):
   102          self.approved()
   103          extra = self.media / "extra.png"
   104          extra.write_bytes(b"x")
   105          req = self.request()
   106          req["files"].append({"role": "overlay", "path": str(extra)})
   107          res = self.run_action(req, execute=True)
   108          self.assertFalse(res["decision"]["allowed"])
   109  
   110      def test_changed_recipient_voids_a_send_approval(self):
   111          req = self.send_request()
   112          env, _c, _s = self.approved(req, "send")
   113          self.assertTrue(self.authorize(env).allowed)
   114          new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
   115          res = self.run_action(new, "send", execute=True)
   116          self.assertFalse(res["decision"]["allowed"])
   117          self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
   118          self.assertEqual(self.writes("send"), 0)
   119  
   120      def test_fewer_recipients_also_voids(self):
   121          req = self.send_request()
   122          self.approved(req, "send")
   123          res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
   124          self.assertFalse(res["decision"]["allowed"])
   125          self.assertEqual(self.writes("send"), 0)
   126  
   127      def test_commitment_change_voids_a_send_approval(self):
   128          req = self.send_request()
   129          self.approved(req, "send")
   130          res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
   131          self.assertFalse(res["decision"]["allowed"])
   132  
   133  
   134  class VersionTwo(GateCase):
   135      def test_registering_v2_voids_the_v1_approval(self):
   136          env1, _c1, _s1 = self.approved()
   137          self.assertTrue(self.authorize(env1).allowed)
   138          req2 = self.request(payload={"caption": "Day 1: v2 caption"})
   139          env2 = self.env(req2)
   140          self.register(env2)
   141          d = self.authorize(env1)
   142          self.assertFalse(d.allowed)
   143          text = " ".join(d.reasons)
   144          self.assertIn("old version", text)
   145          self.assertIn("payload.caption", text)
   146          statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
   147          self.assertEqual(statuses, {"void"})
   148  
   149      def test_v1_approval_does_not_authorize_v2(self):
   150          env1, _c1, _s1 = self.approved()
   151          env2 = self.env(self.request(payload={"caption": "v2"}))
   152          self.register(env2)
   153          d = self.authorize(env2)
   154          self.assertFalse(d.allowed)
   155          self.assertIn("no person has approved", " ".join(d.reasons))
   156          res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
   157          self.assertFalse(res["decision"]["allowed"])
   158          self.assertEqual(self.writes("handoff"), 0)
   159  
   160      def test_v1_short_in_the_v2_thread_is_refused(self):
   161          env1, card1, sh1 = self.approved()
   162          env2 = self.env(self.request(payload={"caption": "v2"}))
   163          card2 = self.register(env2)
   164          r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
   165          self.assertEqual(r["status"], "refused")
   166          self.assertIn("old version", r["reason"])
   167  
   168      def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
   169          env1 = self.env()
   170          card1 = self.register(env1)
   171          env2 = self.env(self.request(payload={"caption": "v2"}))
   172          self.register(env2)
   173          r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
   174          self.assertEqual(r["status"], "refused")
   175          self.assertIn("old version", r["reason"])
   176  
   177      def test_v2_short_in_the_v1_thread_is_refused(self):
   178          env1 = self.env()
   179          card1 = self.register(env1)
   180          env2 = self.env(self.request(payload={"caption": "v2"}))
   181          self.register(env2)
   182          r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
   183          self.assertEqual(r["status"], "refused")
   184  
   185      def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
   186          env1, _c, _s = self.approved()
   187          env2 = self.env(self.request(payload={"caption": "v2"}))
   188          self.register(env2)
   189          env1b = self.env()                     # same bytes as v1 again
   190          self.register(env1b)
   191          d = self.authorize(env1b)
   192          self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived
   193  
   194      def test_reject_voids_every_approval_of_that_digest(self):
   195          env, card, sh = self.approved()
   196          r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
   197          self.assertEqual(r["status"], "recorded")
   198          self.assertFalse(self.authorize(env).allowed)

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b3/test_b3_identity.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
     2  from __future__ import annotations
     3  
     4  import json
     5  from datetime import timedelta
     6  
     7  from gate import carriers, envelope as E, identity, ledger
     8  from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase
     9  
    10  
    11  class BotAndStrangerRefused(GateCase):
    12      def setUp(self):
    13          super().setUp()
    14          self.envelope = self.env()
    15          self.card = self.register(self.envelope)
    16          self.sh = E.short(E.digest(self.envelope))
    17  
    18      def refused(self, message: dict, needle: str | None = None) -> dict:
    19          r = self.decide(self.card, message)
    20          self.assertEqual(r["status"], "refused", r)
    21          if needle:
    22              self.assertIn(needle, r["reason"])
    23          self.assertFalse(self.authorize(self.envelope).allowed)
    24          self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
    25          return r
    26  
    27      def msg(self, **extra):
    28          return self.reply(self.card, f"approve {self.sh}", **extra)
    29  
    30      def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
    31          self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")
    32  
    33      def test_message_with_app_id_is_refused(self):
    34          self.refused(self.msg(app_id="A0123"), "bot-authored")
    35  
    36      def test_message_with_bot_profile_is_refused(self):
    37          self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")
    38  
    39      def test_the_bots_own_user_id_is_refused(self):
    40          self.refused(self.msg(user=BOT_USER), "bot user")
    41  
    42      def test_bot_message_subtype_is_refused(self):
    43          self.refused(self.msg(subtype="bot_message"), "subtype")
    44  
    45      def test_any_subtype_is_refused(self):
    46          for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
    47              with self.subTest(subtype=sub):
    48                  self.refused(self.msg(subtype=sub), "subtype")
    49  
    50      def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
    51          r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
    52          self.assertEqual(r["status"], "recorded")
    53  
    54      def test_edited_reply_is_refused(self):
    55          self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")
    56  
    57      def test_unknown_user_is_refused(self):
    58          self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")
    59  
    60      def test_message_without_user_is_refused(self):
    61          m = self.msg()
    62          del m["user"]
    63          self.refused(m, "no user")
    64  
    65      def test_bot_reply_is_audited_as_a_refusal(self):
    66          self.refused(self.msg(bot_id="B0CGG1BHL9J"))
    67          rows = ledger.audit_rows(self.store, True, "approval.refused")
    68          self.assertEqual(len(rows), 1)
    69          self.assertIn("bot-authored", rows[0]["detail"]["reason"])
    70  
    71      def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
    72          m = self.reply(self.card, "please approve this quickly", bot_id="B1")
    73          r = self.decide(self.card, m)
    74          self.assertEqual(r["status"], "refused")
    75          self.assertEqual(ledger.approval_rows(self.store, True), [])
    76  
    77      def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
    78          """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
    79          copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
    80          self.refused(self.msg(bot_id="B1"))
    81          ok = self.decide(self.card, self.msg())
    82          self.assertEqual(ok["status"], "recorded")
    83  
    84  
    85  class GrammarAndCarriers(GateCase):
    86      def setUp(self):
    87          super().setUp()
    88          self.envelope = self.env()
    89          self.card = self.register(self.envelope)
    90          self.sh = E.short(E.digest(self.envelope))
    91  
    92      def test_typed_name_is_not_an_approval(self):
    93          for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
    94                       f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
    95              with self.subTest(text=text):
    96                  r = self.decide(self.card, self.reply(self.card, text))
    97                  self.assertEqual(r["status"], "ignored", text)
    98          self.assertEqual(ledger.approval_rows(self.store, True), [])
    99          self.assertFalse(self.authorize(self.envelope).allowed)
   100  
   101      def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
   102          self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
   103          self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
   104          self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
   105          self.assertIsNone(identity.parse_decision(None))
   106  
   107      def test_plane_comment_carrier_is_closed(self):
   108          r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
   109                                     message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
   110                                              "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
   111                                              "ts": "9999999999.000001"},
   112                                     channel=None, thread_ts=None, rehearsal=True, now=self.t0)
   113          self.assertNotEqual(r["status"], "recorded")
   114          self.assertFalse(self.authorize(self.envelope).allowed)
   115          ok, why = identity.carrier_status(self.load_people(), "plane_comment")
   116          self.assertFalse(ok)
   117          self.assertIn("closed", why)
   118  
   119      def test_journal_file_screenshot_and_email_are_not_carriers(self):
   120          people = self.load_people()
   121          for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
   122              with self.subTest(carrier=carrier):
   123                  ok, why = identity.carrier_status(people, carrier)
   124                  self.assertFalse(ok)
   125                  self.assertIn("not an approval carrier", why)
   126                  r = ledger.record_decision(self.store, people, carrier=carrier,
   127                                             message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
   128                                             channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
   129                  self.assertEqual(r["status"], "refused")
   130          self.assertEqual(ledger.approval_rows(self.store, True), [])
   131  
   132      def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
   133          other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
   134          r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
   135          self.assertEqual(r["status"], "refused")
   136          self.assertIn("not in the thread", r["reason"])
   137          r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
   138          self.assertEqual(r["status"], "refused")
   139          early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
   140          r = self.decide(self.card, early)
   141          self.assertEqual(r["status"], "refused")
   142          self.assertIn("not later than the review card", r["reason"])
   143          self.assertEqual(ledger.approval_rows(self.store, True), [])
   144  
   145      def test_reply_dated_in_the_future_is_refused(self):
   146          r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
   147          self.assertEqual(r["status"], "refused")
   148          self.assertIn("future", r["reason"])
   149  
   150      def test_no_card_means_no_approval(self):
   151          env = self.env(self.request(target_ref="no-card-target"))
   152          self.register(env, card=False)
   153          sh = E.short(E.digest(env))
   154          r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
   155          self.assertEqual(r["status"], "refused")
   156          self.assertIn("no review card", r["reason"])
   157  
   158      def test_the_same_message_is_recorded_once(self):
   159          m = self.reply(self.card, f"approve {self.sh}")
   160          a = self.decide(self.card, m)
   161          b = self.decide(self.card, m)
   162          self.assertEqual(a["status"], "recorded")
   163          self.assertEqual(a["approval_id"], b["approval_id"])
   164          self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)
   165  
   166  
   167  class RolesAndAllowlist(GateCase):
   168      def test_alex_may_approve_a_post(self):
   169          env, _c, _s = self.approved(user=ALEX)
   170          d = self.authorize(env)
   171          self.assertTrue(d.allowed)
   172          self.assertEqual(d.approver, "alex")
   173  
   174      def test_alex_and_meagan_cannot_approve_a_send(self):
   175          req = self.send_request()
   176          env = self.env(req, "send")
   177          card = self.register(env)
   178          sh = E.short(E.digest(env))
   179          for user in (ALEX, MEAGAN):
   180              r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   181              self.assertEqual(r["status"], "refused", user)
   182              self.assertIn("may not decide gate send", r["reason"])
   183          self.assertFalse(self.authorize(env).allowed)
   184  
   185      def test_only_devin_may_approve_spend(self):
   186          from gate import spend as S
   187          req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
   188          env = E.build(req, action="spend")
   189          card = self.register(env)
   190          sh = E.short(E.digest(env))
   191          r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
   192          self.assertEqual(r["status"], "refused")
   193          r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
   194          self.assertEqual(r["status"], "recorded")
   195  
   196      def test_aeo_page_is_meagan_only(self):
   197          req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
   198          env = self.env(req)
   199          card = self.register(env)
   200          sh = E.short(E.digest(env))
   201          for user in (DEVIN, ALEX):
   202              r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   203              self.assertEqual(r["status"], "refused", user)
   204          r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
   205          self.assertEqual(r["status"], "recorded")
   206          self.assertTrue(self.authorize(env).allowed)
   207  
   208      def test_code_gate_has_no_human_approver(self):
   209          self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])
   210  
   211      def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
   212          env, _c, _s = self.approved()
   213          self.assertTrue(self.authorize(env).allowed)
   214          self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
   215          self.write_people()
   216          d = self.authorize(env)
   217          self.assertFalse(d.allowed)
   218          self.assertIn("may not decide gate post", " ".join(d.reasons))
   219  
   220      def test_a_person_who_loses_their_slack_id_cannot_decide(self):
   221          env = self.env()
   222          card = self.register(env)
   223          for p in self.people["people"]:
   224              if p["id"] == "alex":
   225                  p["slack_user_id"] = None
   226          self.write_people()
   227          r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
   228          self.assertEqual(r["status"], "refused")
   229  
   230      def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
   231          self.people["people"][0]["slack_user_id"] = BOT_USER
   232          self.write_people()
   233          with self.assertRaises(identity.PeopleError):
   234              self.load_people()
   235  
   236      def test_a_closed_carrier_voids_standing_approvals(self):
   237          env, _c, _s = self.approved()
   238          self.people["carriers"]["slack_thread"]["enabled"] = False
   239          self.write_people()
   240          d = self.authorize(env)
   241          self.assertFalse(d.allowed)
   242          self.assertIn("closed", " ".join(d.reasons))
   243  
   244  
   245  class ForgedRows(GateCase):
   246      def forged_row(self, env: dict) -> dict:
   247          d = E.digest(env)
   248          return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
   249                  "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
   250                  "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
   251                  "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
   252                  "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}
   253  
   254      def test_a_row_written_outside_the_gate_is_refused(self):
   255          env = self.env()
   256          self.register(env)
   257          self.store.append("approvals", self.forged_row(env), rehearsal=True)
   258          d = self.authorize(env)
   259          self.assertFalse(d.allowed)
   260          self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
   261          res = self.run_action(self.request(), execute=True)
   262          self.assertFalse(res["decision"]["allowed"])
   263          self.assertEqual(self.writes("handoff"), 0)
   264  
   265      def test_a_forged_row_is_named_by_the_cross_check(self):
   266          env = self.env()
   267          self.register(env)
   268          row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
   269          problems = ledger.cross_check(self.store, True)
   270          self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)
   271  
   272      def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
   273          env = self.env()
   274          self.store.append("approvals", self.forged_row(env), rehearsal=True)
   275          d = self.authorize(env)
   276          self.assertFalse(d.allowed)
   277  
   278      def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
   279          env, _c, _s = self.approved()
   280          other = self.env(self.request(target_ref="other-target"))
   281          self.register(other)
   282          row = self.forged_row(other)
   283          real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
   284          row["id"] = real["id"]
   285          # positive control: the other digest is registered but has no approval yet
   286          self.assertFalse(self.authorize(other).allowed)
   287          with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
   288              fh.write(json.dumps(row, sort_keys=True) + "\n")
   289          d = self.authorize(other, consume=True)
   290          self.assertFalse(d.allowed)
   291          self.assertFalse(d.consumed)
   292          res = self.run_action(self.request(target_ref="other-target"), execute=True)
   293          self.assertFalse(res["decision"]["allowed"])
   294          self.assertTrue(d.reasons)
   295  
   296      def test_an_edited_expiry_in_the_approvals_file_is_named(self):
   297          env, _c, _s = self.approved()
   298          path = self.store.table_path("approvals", True)
   299          rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   300          rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
   301          path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   302          problems = ledger.cross_check(self.store, True)
   303          self.assertTrue(any("expires_at differs" in p for p in problems), problems)
   304  
   305      def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
   306          env, _c, _s = self.approved()
   307          self.assertTrue(self.authorize(env, consume=True).consumed)
   308          path = self.store.table_path("approvals", True)
   309          rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   310          for r in rows:
   311              if r["status"] == "consumed":
   312                  r["status"] = "active"
   313          path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   314          problems = ledger.cross_check(self.store, True)
   315          self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
   316          d = self.authorize(env, consume=True)
   317          self.assertFalse(d.allowed)
   318          self.assertEqual(self.writes("handoff"), 0)
   319  
   320  
   321  class LiveCarrierRecheck(GateCase):
   322      """--execute on the live store fetches the decision message again; every failure to look is a refusal."""
   323  
   324      def setUp(self):
   325          super().setUp()
   326          self.envelope = self.env()
   327          self.card = self.register(self.envelope)
   328          self.sh = E.short(E.digest(self.envelope))
   329          self.message = self.reply(self.card, f"approve {self.sh}")
   330          self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
   331          self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}
   332  
   333      def live(self, reader):
   334          def verifier(people, evidence):
   335              return carriers.verify_slack_evidence(people, evidence, reader=reader)
   336          return self.authorize(self.envelope, require_live=True, verifier=verifier)
   337  
   338      def test_unchanged_message_passes(self):
   339          d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
   340          self.assertTrue(d.allowed, d.reasons)
   341  
   342      def test_missing_message_is_refused(self):
   343          d = self.live(lambda ch, ts: [self.root_msg])
   344          self.assertFalse(d.allowed)
   345          self.assertIn("no longer in the thread", " ".join(d.reasons))
   346  
   347      def test_edited_message_is_refused(self):
   348          d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
   349          self.assertFalse(d.allowed)
   350          self.assertIn("edited", " ".join(d.reasons))
   351  
   352      def test_changed_text_is_refused(self):
   353          d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
   354          self.assertFalse(d.allowed)
   355          self.assertIn("text changed", " ".join(d.reasons))
   356  
   357      def test_changed_author_is_refused(self):
   358          d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
   359          self.assertFalse(d.allowed)
   360          self.assertIn("author changed", " ".join(d.reasons))
   361  
   362      def test_message_now_carrying_bot_markers_is_refused(self):
   363          d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
   364          self.assertFalse(d.allowed)
   365  
   366      def test_reader_error_is_refused(self):
   367          def boom(ch, ts):
   368              raise RuntimeError("slack is down")
   369          d = self.live(boom)
   370          self.assertFalse(d.allowed)
   371          self.assertIn("could not read the thread", " ".join(d.reasons))
   372  
   373      def test_verifier_exception_is_refused(self):
   374          def verifier(people, evidence):
   375              raise RuntimeError("bad")
   376          d = self.authorize(self.envelope, require_live=True, verifier=verifier)
   377          self.assertFalse(d.allowed)
   378          self.assertIn("live carrier check failed", " ".join(d.reasons))
   379  
   380      def test_no_verifier_is_refused_fail_closed(self):
   381          d = self.authorize(self.envelope, require_live=True, verifier=None)
   382          self.assertFalse(d.allowed)
   383          self.assertIn("fail closed", " ".join(d.reasons))
   384  
   385      def test_a_failed_live_check_consumes_nothing(self):
   386          def verifier(people, evidence):
   387              return False, "nope"
   388          d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
   389          self.assertFalse(d.allowed)
   390          self.assertFalse(d.consumed)
   391          self.assertTrue(self.authorize(self.envelope).allowed)
   392  
   393      def test_rehearsal_never_asks_slack(self):
   394          """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
   395          res = self.run_action(self.request(), execute=True, rehearsal=True,
   396                                verifier=lambda p, e: (False, "offline"))
   397          self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
   398          self.assertEqual(self.writes("handoff"), 1)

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/gate/sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/gate/actions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 300 400' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'def |sink_counts|status|rehearsal|data/' 03-pipelines/gate/cli.py 03-pipelines/_lib/paths.py 03-pipelines/gate/core.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Inert sinks that count their writes (B1, B2).
     2  
     3  The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
     4  `handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
     5  receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
     6  and the call is counted so a test can assert the count is zero.
     7  
     8  Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
     9  from several processes add up and a test can count them without trusting an in-memory number.
    10  """
    11  from __future__ import annotations
    12  
    13  import json
    14  import os
    15  import shutil
    16  import tempfile
    17  from pathlib import Path
    18  
    19  from _lib.data import Store, utc_now
    20  from _lib.hashing import sha256_file
    21  
    22  from . import envelope as env_mod, ledger
    23  
    24  REAL_KINDS = ("handoff", "send", "spend")
    25  TRIPWIRES = ("post", "client_write", "vendor_call")
    26  
    27  
    28  class SinkRefused(RuntimeError):
    29      pass
    30  
    31  
    32  class Tripwire(RuntimeError):
    33      pass
    34  
    35  
    36  def sink_dir(store: Store, rehearsal: bool) -> Path:
    37      return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")
    38  
    39  
    40  def _append_line(path: Path, obj: dict) -> None:
    41      path.parent.mkdir(parents=True, exist_ok=True)
    42      line = (json.dumps(obj, sort_keys=True) + "\n").encode()
    43      fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    44      try:
    45          os.write(fd, line)
    46          os.fsync(fd)
    47      finally:
    48          os.close(fd)
    49  
    50  
    51  def count(store: Store, kind: str, *, rehearsal: bool = False) -> int:
    52      p = sink_dir(store, rehearsal) / f"{kind}.log"
    53      if not p.exists():
    54          return 0
    55      return sum(1 for ln in p.read_text().splitlines() if ln.strip())
    56  
    57  
    58  def counts(store: Store, *, rehearsal: bool = False) -> dict[str, int]:
    59      """Writes per sink (post, client_write and vendor_call are never written), plus blocked attempts."""
    60      return {k: count(store, k, rehearsal=rehearsal) for k in REAL_KINDS + TRIPWIRES + ("refused", "blocked")}
    61  
    62  
    63  def trip(store: Store, kind: str, detail: str = "", *, rehearsal: bool = False) -> None:
    64      """Called by any code that tries to post, write a client record or call a vendor. Always raises; the
    65      attempt is logged to blocked.log and the sink's own write count stays zero."""
    66      if kind not in TRIPWIRES:
    67          raise ValueError(f"unknown tripwire {kind!r}")
    68      _append_line(sink_dir(store, rehearsal) / "blocked.log", {"at": utc_now(), "kind": kind, "detail": detail})
    69      raise Tripwire(f"{kind} is not available in this engine: it never posts, writes client records or calls a vendor")
    70  
    71  
    72  def _refuse(store: Store, kind: str, approval_id: str, why: str, rehearsal: bool) -> None:
    73      _append_line(sink_dir(store, rehearsal) / "refused.log",
    74                   {"at": utc_now(), "kind": kind, "approval_id": approval_id, "why": why})
    75      raise SinkRefused(f"{kind} sink refused: {why}")
    76  
    77  
    78  def _receipt_ok(store: Store, kind: str, approval_id: str, digest: str, envelope: dict, rehearsal: bool) -> str | None:
    79      """None when the ledger holds an allowed, consumed decision for exactly this action, approval, envelope and
    80      destination, and nothing has been written for it yet."""
    81      try:
    82          if env_mod.digest(envelope) != digest:
    83              return "the envelope does not hash to the digest that was approved"
    84      except Exception as exc:
    85          return f"the envelope cannot be hashed: {exc}"
    86      if envelope.get("action") != kind or env_mod.ACTION_GATE.get(kind) != envelope.get("gate"):
    87          return f"the envelope is a {envelope.get('action')!r} on gate {envelope.get('gate')!r}, not a {kind}"
    88      dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
    89             if r["detail"].get("approval_id") == approval_id and r["detail"].get("digest") == digest
    90             and r["detail"].get("allowed") and r["detail"].get("consumed") and r["detail"].get("action") == kind]
    91      if not dec:
    92          return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
    93      by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    94      heads = [r for r in by_id.values() if ledger.root_id(by_id, r) == approval_id
    95               and not any(x.get("supersedes") == r["id"] for x in by_id.values())]
    96      if not heads or heads[0].get("status") != "consumed":
    97          return "approval is not consumed in approvals"
    98      h = heads[0]
    99      if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
   100              h.get("destination") != envelope.get("destination") or h.get("target_ref") != envelope.get("target_ref"):
   101          return "the approval is bound to a different digest, gate, destination or target than this envelope"
   102      reg = ledger.registration_for_digest(store, digest, rehearsal)
   103      if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
   104          return "the envelope is not the registered one"
   105      if any(r["detail"].get("approval_id") == approval_id
   106             for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
   107          return "this approval already has a receipt"
   108      return None
   109  
   110  
   111  def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
   112            envelope: dict, rehearsal: bool = False) -> dict:
   113      """Write one outbox item and count it. There is no way to skip the approval check. `files` is
   114      [(role, path)]. Each file is copied into a staging folder first and the STAGED bytes are hashed against the
   115      envelope; only then is the folder moved into place in one step, so a source that changes between the
   116      check and the copy, or a copy that fails half way, can never leave approved-looking bytes behind."""
   117      if kind not in REAL_KINDS:
   118          raise ValueError(f"unknown sink {kind!r}")
   119      with store.writer_lock():
   120          problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
   121          if problem:
   122              _refuse(store, kind, approval_id, problem, rehearsal)
   123          base = sink_dir(store, rehearsal) / kind
   124          out = base / f"{digest[:12]}-{approval_id}"
   125          if out.exists():
   126              _refuse(store, kind, approval_id, "an outbox folder for this approval already exists", rehearsal)
   127          base.mkdir(parents=True, exist_ok=True)
   128          stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
   129          try:
   130              saved, staged_hashes = [], []
   131              for role, p in files:
   132                  dest = stage / f"{role}-{Path(p).name}"
   133                  n = 0
   134                  while dest.exists():
   135                      n += 1
   136                      dest = stage / f"{role}-{n}-{Path(p).name}"
   137                  shutil.copyfile(p, dest)
   138                  h = sha256_file(dest)
   139                  staged_hashes.append((h, role))
   140                  saved.append({"role": role, "name": dest.name, "sha256": h})
   141              want = sorted((f["sha256"], f["role"]) for f in envelope["files"])
   142              if want != sorted(staged_hashes):
   143                  _refuse(store, kind, approval_id, "the copied bytes differ from the approved envelope", rehearsal)
   144              (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
   145              os.rename(stage, out)
   146          except SinkRefused:
   147              shutil.rmtree(stage, ignore_errors=True)
   148              raise
   149          except Exception as exc:
   150              shutil.rmtree(stage, ignore_errors=True)
   151              _refuse(store, kind, approval_id, f"copy failed, nothing was written: {exc}", rehearsal)
   152          for f in saved:
   153              f["path"] = str(out / f.pop("name"))
   154          entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
   155                   "out": str(out), "files": saved,
   156                   "note": "inert sink: nothing was posted, sent or spent"}
   157          _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
   158          return entry
   159  
   160  
   161  def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
   162                  rehearsal: bool = False) -> dict:
   163      """Counter line for a spend the gate allowed (the ledger row is the record; this proves one write)."""
   164      entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
   165      _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
   166      return entry

 succeeded in 0ms:
     1  """`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.
     2  
     3  Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
     4    stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
     5    -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
     6    -> append the receipt audit row (idempotency key receipt:<action>:<approval>).
     7  
     8  Dry run is the default: it runs every check, writes no sink and consumes nothing.
     9  """
    10  from __future__ import annotations
    11  
    12  import shutil
    13  import tempfile
    14  from datetime import datetime
    15  from pathlib import Path
    16  
    17  from _lib.data import Store
    18  
    19  from . import core, envelope as env_mod, identity, ledger, sinks
    20  
    21  ACTIONS = {"handoff": "handoff", "send": "send"}
    22  
    23  
    24  def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    25      """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    26      req = dict(request)
    27      out_files, pairs = [], []
    28      for i, f in enumerate(request.get("files") or []):
    29          if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
    30              raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
    31          src = Path(f["path"])
    32          if not src.is_absolute() and base is not None:
    33              src = base / src
    34          if not src.is_file():
    35              raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
    36          dst = into / f"{i:02d}-{src.name}"
    37          shutil.copyfile(src, dst)
    38          out_files.append({"path": str(dst), "role": f["role"]})
    39          pairs.append((f["role"], dst))
    40      req["files"] = out_files
    41      return req, pairs
    42  
    43  
    44  def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
    45          rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
    46          verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    47      """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    48      if action not in ACTIONS:
    49          raise ValueError(f"unknown action {action!r}")
    50      people = people or identity.load(store.root)
    51      with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
    52          try:
    53              staged, pairs = stage(request, base, Path(tmp))
    54              env = env_mod.build(staged, action=action)
    55          except env_mod.EnvelopeError as exc:
    56              dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
    57              ledger.audit(store, "gate.decision", "gate", None,
    58                           {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
    59                           rehearsal=rehearsal)
    60              return {"decision": dec.as_dict(), "receipt": None}
    61          dest = destination if destination is not None else env["destination"]
    62          with store.writer_lock():
    63              ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
    64                           {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
    65              dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
    66                                   people=people, verifier=verifier, require_live=execute and not rehearsal)
    67              receipt = None
    68              if dec.allowed and execute:
    69                  entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
    70                                      envelope=env, rehearsal=rehearsal)
    71                  row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
    72                                     {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
    73                                      "target_ref": env["target_ref"], "destination": env["destination"],
    74                                      "out": entry["out"], "inert": True},
    75                                     rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
    76                  receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
    77                             "digest": dec.digest, "inert": True}
    78          return {"decision": dec.as_dict(), "receipt": receipt}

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

 succeeded in 0ms:
03-pipelines/gate/cli.py:11:def _out(obj) -> None:
03-pipelines/gate/cli.py:15:def _store():
03-pipelines/gate/cli.py:20:def _load_request(path: str) -> dict:
03-pipelines/gate/cli.py:25:def register_request(a) -> int:
03-pipelines/gate/cli.py:38:def _register_env(store, env: dict, a) -> int:
03-pipelines/gate/cli.py:41:    _row, new = ledger.register(store, env, rehearsal=a.rehearsal)
03-pipelines/gate/cli.py:45:        if a.rehearsal:
03-pipelines/gate/cli.py:46:            _out({**out, "error": "rehearsal never contacts Slack"})
03-pipelines/gate/cli.py:53:def _approvers(store, env: dict) -> list[str]:
03-pipelines/gate/cli.py:58:def _post_card(store, env: dict, d: str) -> dict:
03-pipelines/gate/cli.py:61:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:78:def ingest(a) -> int:
03-pipelines/gate/cli.py:82:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:105:            if r["status"] != "ignored":
03-pipelines/gate/cli.py:111:def record_reply(a) -> int:
03-pipelines/gate/cli.py:112:    """Rehearsal only: feed one carrier message into the rehearsal store."""
03-pipelines/gate/cli.py:114:    if not a.rehearsal:
03-pipelines/gate/cli.py:115:        _out({"ok": False, "error": "record-reply is for the rehearsal store only; live decisions come from Slack through `engine gate ingest`"})
03-pipelines/gate/cli.py:121:                               thread_ts=a.thread_ts, rehearsal=True)
03-pipelines/gate/cli.py:123:    return 0 if r["status"] != "refused" else 1
03-pipelines/gate/cli.py:126:def record_card(a) -> int:
03-pipelines/gate/cli.py:129:    if not a.rehearsal:
03-pipelines/gate/cli.py:130:        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
03-pipelines/gate/cli.py:136:    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
03-pipelines/gate/cli.py:141:def status(a) -> int:
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:149:    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
03-pipelines/gate/cli.py:150:    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
03-pipelines/gate/cli.py:152:          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
03-pipelines/gate/cli.py:153:          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
03-pipelines/gate/cli.py:155:          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
03-pipelines/gate/cli.py:160:def spend_cmd(a) -> int:
03-pipelines/gate/cli.py:164:                 ticket=a.ticket, run_id=a.run_id, cost_probe=a.cost_probe, execute=a.execute, rehearsal=a.rehearsal)
03-pipelines/gate/cli.py:169:def spend_register(a) -> int:
03-pipelines/gate/cli.py:182:def scan_cmd(a) -> int:
03-pipelines/gate/cli.py:189:def carrier_cmd(a) -> int:
03-pipelines/gate/cli.py:194:def register(parser) -> None:
03-pipelines/gate/cli.py:197:    def flags(p):
03-pipelines/gate/cli.py:198:        p.add_argument("--rehearsal", action="store_true",
03-pipelines/gate/cli.py:199:                       help="use the rehearsal store (never contacts Slack or a vendor)")
03-pipelines/gate/cli.py:221:    p = flags(sub.add_parser("record-reply", help="rehearsal only: record one reply message from a JSON file"))
03-pipelines/gate/cli.py:227:    p = flags(sub.add_parser("record-card", help="rehearsal only: bind a review card thread to a digest"))
03-pipelines/gate/cli.py:233:    p = flags(sub.add_parser("status", help="show a registered request, its approvals and the sink counts"))
03-pipelines/gate/cli.py:235:    p.set_defaults(func=status)
03-pipelines/_lib/paths.py:17:def engine_root() -> Path:
03-pipelines/_lib/paths.py:22:def pipelines_dir(root: Path | None = None) -> Path:
03-pipelines/_lib/paths.py:26:def data_dir(root: Path | None = None) -> Path:
03-pipelines/_lib/paths.py:30:def bootstrap() -> Path:
03-pipelines/_lib/paths.py:38:def rel_to_root(path: str | Path, root: Path | None = None) -> str:
03-pipelines/gate/core.py:11:  4. approval row: gate, target, destination and digest match; status active; not expired
03-pipelines/gate/core.py:18:  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
03-pipelines/gate/core.py:50:    def short(self) -> str | None:
03-pipelines/gate/core.py:53:    def as_dict(self) -> dict:
03-pipelines/gate/core.py:59:def _dt(s: str) -> datetime:
03-pipelines/gate/core.py:63:def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
03-pipelines/gate/core.py:64:              rehearsal: bool) -> list[str]:
03-pipelines/gate/core.py:68:    st = apr.get("status")
03-pipelines/gate/core.py:93:    ok, why_c = identity.carrier_status(people, apr["carrier"])
03-pipelines/gate/core.py:101:    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
03-pipelines/gate/core.py:103:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:114:        card = ledger.card_for(store, d, rehearsal)
03-pipelines/gate/core.py:125:def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
03-pipelines/gate/core.py:126:    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
03-pipelines/gate/core.py:127:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:139:def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
03-pipelines/gate/core.py:140:              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
03-pipelines/gate/core.py:144:    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
03-pipelines/gate/core.py:146:    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
03-pipelines/gate/core.py:150:    if not rehearsal:
03-pipelines/gate/core.py:158:            _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:167:            _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:170:        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
03-pipelines/gate/core.py:174:            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
03-pipelines/gate/core.py:175:        reg = ledger.registration_for_digest(store, d, rehearsal)
03-pipelines/gate/core.py:176:        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
03-pipelines/gate/core.py:193:        def window_problems(at: datetime) -> list[str]:
03-pipelines/gate/core.py:208:        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
03-pipelines/gate/core.py:212:            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
03-pipelines/gate/core.py:226:                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
03-pipelines/gate/core.py:233:                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
03-pipelines/gate/core.py:236:                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
03-pipelines/gate/core.py:244:        _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:248:def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
03-pipelines/gate/core.py:252:                  "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)
03-pipelines/gate/core.py:255:def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b4/test_b4_concurrency.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b4/_worker.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/_lib/paths.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """B4: concurrent handoffs on one approval give at most one receipt."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import subprocess
     6  import sys
     7  from pathlib import Path
     8  
     9  from gate import ledger, sinks
    10  from gatelib import GateCase
    11  
    12  WORKER = Path(__file__).with_name("_worker.py")
    13  CALLERS = 8
    14  
    15  
    16  class ConcurrentUse(GateCase):
    17      def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
    18          rf = self.root / "request.json"
    19          rf.write_text(json.dumps(req))
    20          go = self.root / "go"
    21          procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
    22                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
    23                   for _ in range(n)]
    24          go.write_text("go")
    25          out = []
    26          for p in procs:
    27              so, se = p.communicate(timeout=120)
    28              self.assertEqual(p.returncode, 0, se)
    29              out.append(json.loads(so.strip().splitlines()[-1]))
    30          return out
    31  
    32      def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
    33          self.approved()
    34          results = self.race(self.request(), "handoff")
    35          self.assertEqual(sum(r["allowed"] for r in results), 1, results)
    36          self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    37          self.assertEqual(self.writes("handoff"), 1)
    38          self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
    39          self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
    40          losers = [r for r in results if not r["allowed"]]
    41          self.assertEqual(len(losers), CALLERS - 1)
    42          for r in losers:
    43              self.assertIn("consumed", " ".join(r["reasons"]))
    44  
    45      def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
    46          self.approved()
    47          self.race(self.request(), "handoff")
    48          ok, msg = self.store.verify_audit_chain(rehearsal=True)
    49          self.assertTrue(ok, msg)
    50          self.assertEqual(ledger.cross_check(self.store, True), [])
    51  
    52      def test_two_approvals_allow_at_most_two_receipts(self):
    53          env, card, sh = self.approved()
    54          from datetime import timedelta
    55          from gatelib import ALEX
    56          self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
    57          results = self.race(self.request(), "handoff")
    58          self.assertEqual(sum(r["receipt"] for r in results), 2, results)
    59          self.assertEqual(self.writes("handoff"), 2)
    60  
    61      def test_concurrent_sends_give_exactly_one_receipt(self):
    62          req = self.send_request()
    63          self.approved(req, "send")
    64          results = self.race(req, "send")
    65          self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    66          self.assertEqual(self.writes("send"), 1)
    67  
    68      def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
    69          self.approved()
    70          first = self.run_action(self.request(), execute=True)
    71          self.assertTrue(first["receipt"])
    72          replay = self.race(self.request(), "handoff", n=3)
    73          self.assertEqual(sum(r["receipt"] for r in replay), 0)
    74          self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)

 succeeded in 0ms:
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

 succeeded in 0ms:
     1  """One concurrent caller for the b4 test: wait for the start file, then run one `handoff` with --execute."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import sys
     6  import time
     7  from pathlib import Path
     8  
     9  root, request_file, go_file, action = sys.argv[1:5]
    10  engine = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(engine / "03-pipelines"))
    12  
    13  from _lib.data import Store            # noqa: E402
    14  from gate import actions               # noqa: E402
    15  
    16  store = Store(root)
    17  req = json.loads(Path(request_file).read_text())
    18  deadline = time.time() + 30
    19  while not Path(go_file).exists() and time.time() < deadline:
    20      time.sleep(0.002)
    21  res = actions.run(store, req, action=action, execute=True, rehearsal=True)
    22  print(json.dumps({"allowed": res["decision"]["allowed"], "consumed": res["decision"]["consumed"],
    23                    "receipt": bool(res["receipt"]), "reasons": res["decision"]["reasons"]}))

 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b4/test_b4_lifecycle.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """B4: expired, consumed, revoked and wrong-destination approvals are refused; one approval is used once."""
     2  from __future__ import annotations
     3  
     4  from datetime import timedelta
     5  
     6  from gate import envelope as E, identity, ledger
     7  from gatelib import ALEX, DEVIN, GateCase, iso
     8  
     9  
    10  class Expiry(GateCase):
    11      def long_window(self):
    12          return self.request(window={"not_before": iso(self.t0 - timedelta(hours=1)),
    13                                      "not_after": iso(self.t0 + timedelta(days=30))})
    14  
    15      def test_default_ttl_is_72_hours(self):
    16          env, _c, _s = self.approved(self.long_window())
    17          row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    18          decided = E.parse_ts(row["approved_at"])
    19          self.assertEqual(E.parse_ts(row["expires_at"]) - decided, timedelta(hours=72))
    20  
    21      def test_valid_at_71_hours_and_refused_at_73(self):
    22          env, _c, _s = self.approved(self.long_window())
    23          decided = self.t0 - timedelta(minutes=10)
    24          self.assertTrue(self.authorize(env, now=decided + timedelta(hours=71)).allowed)
    25          d = self.authorize(env, now=decided + timedelta(hours=73))
    26          self.assertFalse(d.allowed)
    27          self.assertIn("expired at", " ".join(d.reasons))
    28  
    29      def test_an_expired_approval_writes_nothing(self):
    30          self.approved(self.long_window())
    31          res = self.run_action(self.long_window(), execute=True, now=self.t0 + timedelta(hours=80))
    32          self.assertFalse(res["decision"]["allowed"])
    33          self.assertIn("expired", " ".join(res["decision"]["reasons"]))
    34          self.assertEqual(self.writes("handoff"), 0)
    35  
    36      def test_ttl_never_passes_168_hours_whatever_people_json_says(self):
    37          self.people["policy"]["approval_ttl_hours"] = 5000
    38          self.write_people()
    39          self.assertEqual(identity.ttl_hours(self.load_people()), 168)
    40          env, _c, _s = self.approved(self.long_window())
    41          row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    42          self.assertEqual(E.parse_ts(row["expires_at"]) - E.parse_ts(row["approved_at"]), timedelta(hours=168))
    43  
    44      def test_approval_never_outlives_the_window(self):
    45          env, _c, _s = self.approved()          # window closes 48 h from t0
    46          row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    47          self.assertEqual(E.parse_ts(row["expires_at"]), E.parse_ts(env["window"]["not_after"]))
    48  
    49      def test_window_not_yet_open_and_already_closed_are_refused(self):
    50          env, _c, _s = self.approved()
    51          d = self.authorize(env, now=self.t0 - timedelta(hours=2))
    52          self.assertFalse(d.allowed)
    53          self.assertIn("window opens at", " ".join(d.reasons))
    54          d = self.authorize(env, now=self.t0 + timedelta(hours=49))
    55          self.assertFalse(d.allowed)
    56          self.assertIn("window closed at", " ".join(d.reasons))
    57  
    58  
    59  class SingleUse(GateCase):
    60      def test_second_use_of_one_approval_is_refused(self):
    61          self.approved()
    62          first = self.run_action(self.request(), execute=True)
    63          second = self.run_action(self.request(), execute=True)
    64          self.assertTrue(first["decision"]["allowed"])
    65          self.assertTrue(first["decision"]["consumed"])
    66          self.assertFalse(second["decision"]["allowed"])
    67          self.assertIn("consumed", " ".join(second["decision"]["reasons"]))
    68          self.assertIsNone(second["receipt"])
    69          self.assertEqual(self.writes("handoff"), 1)
    70          self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
    71  
    72      def test_a_second_approval_buys_exactly_one_more_use(self):
    73          env, card, sh = self.approved()
    74          self.run_action(self.request(), execute=True)
    75          again = self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
    76          self.assertEqual(again["status"], "recorded")
    77          self.assertTrue(self.run_action(self.request(), execute=True)["decision"]["allowed"])
    78          self.assertFalse(self.run_action(self.request(), execute=True)["decision"]["allowed"])
    79          self.assertEqual(self.writes("handoff"), 2)
    80  
    81      def test_two_approvals_are_not_consumed_together(self):
    82          env, card, sh = self.approved()
    83          self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=2)))
    84          d = self.authorize(env, consume=True)
    85          self.assertTrue(d.consumed)
    86          d2 = self.authorize(env)
    87          self.assertTrue(d2.allowed)              # the second approval is still unused
    88          self.assertNotEqual(d.approval_id, d2.approval_id)
    89  
    90      def test_consuming_in_a_dry_run_is_impossible(self):
    91          env, _c, _s = self.approved()
    92          for _ in range(3):
    93              self.assertTrue(self.authorize(env).allowed)
    94          self.assertEqual(ledger.audit_rows(self.store, True, "approval.consumed"), [])
    95  
    96  
    97  class Revocation(GateCase):
    98      def test_revoked_before_use_is_refused(self):
    99          env, card, sh = self.approved()
   100          r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
   101          self.assertEqual(r["status"], "recorded")
   102          d = self.authorize(env)
   103          self.assertFalse(d.allowed)
   104          self.assertIn("revoked", " ".join(d.reasons))
   105          res = self.run_action(self.request(), execute=True)
   106          self.assertFalse(res["decision"]["allowed"])
   107          self.assertEqual(self.writes("handoff"), 0)
   108  
   109      def test_revoke_by_someone_who_may_not_decide_is_refused(self):
   110          env, card, sh = self.approved()
   111          r = self.decide(card, self.reply(card, f"revoke {sh}", user="U_STRANGER", at=self.t0 - timedelta(minutes=5)))
   112          self.assertEqual(r["status"], "refused")
   113          self.assertTrue(self.authorize(env).allowed)
   114  
   115      def test_revoke_after_use_is_refused_and_changes_nothing(self):
   116          env, card, sh = self.approved()
   117          self.run_action(self.request(), execute=True)
   118          r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
   119          self.assertEqual(r["status"], "refused")
   120          self.assertIn("already used", r["reason"])
   121          self.assertEqual(self.writes("handoff"), 1)
   122          self.assertEqual(ledger.cross_check(self.store, True), [])
   123  
   124      def test_revoke_with_nothing_to_revoke_is_refused(self):
   125          env = self.env()
   126          card = self.register(env)
   127          r = self.decide(card, self.reply(card, f"revoke {E.short(E.digest(env))}"))
   128          self.assertEqual(r["status"], "refused")
   129          self.assertIn("nothing to revoke", r["reason"])
   130  
   131      def test_a_later_approve_does_not_resurrect_a_revoked_one_but_creates_a_new_one(self):
   132          env, card, sh = self.approved()
   133          self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=6)))
   134          self.assertFalse(self.authorize(env).allowed)
   135          self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
   136          self.assertTrue(self.authorize(env).allowed)
   137  
   138  
   139  class Destination(GateCase):
   140      def test_wrong_destination_is_refused(self):
   141          env, _c, _s = self.approved()
   142          d = self.authorize(env, destination="instagram:@someone_else")
   143          self.assertFalse(d.allowed)
   144          self.assertIn("is not the approved destination", " ".join(d.reasons))
   145  
   146      def test_wrong_destination_through_the_action_writes_nothing(self):
   147          self.approved()
   148          res = self.run_action(self.request(), execute=True, destination="tiktok:@zsagent")
   149          self.assertFalse(res["decision"]["allowed"])
   150          self.assertEqual(self.writes("handoff"), 0)
   151          again = self.run_action(self.request(), execute=True)
   152          self.assertTrue(again["decision"]["allowed"], "a refused try must not burn the approval")
   153  
   154      def test_an_approval_row_for_another_destination_is_refused(self):
   155          """Even if a row's destination field disagrees with the envelope, the gate compares them."""
   156          env, _c, _s = self.approved()
   157          path = self.store.table_path("approvals", True)
   158          import json
   159          rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   160          rows[0]["destination"] = "instagram:@elsewhere"
   161          path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   162          d = self.authorize(env)
   163          self.assertFalse(d.allowed)
   164  
   165      def test_gate_mismatch_post_approval_cannot_send(self):
   166          """A post approval (Alex may give one) cannot authorize a send of the same bytes."""
   167          req = self.request()
   168          env, _c, _s = self.approved(req, user=ALEX)
   169          send_req = self.send_request(files=req["files"])
   170          res = self.run_action(send_req, "send", execute=True)
   171          self.assertFalse(res["decision"]["allowed"])
   172          self.assertEqual(self.writes("send"), 0)
   173  
   174      def test_action_gate_mismatch_is_refused(self):
   175          from gate import envelope as env_mod
   176          with self.assertRaises(env_mod.EnvelopeError):
   177              E.build(self.request(gate="send"), action="handoff")

codex
The mutation, bot identity, and concurrency tests contain real assertions. I’m checking whether the window tests cover both boundaries and whether HG2 measures tripwire results from the same temporary roots used by its probes.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/gate/envelope.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/gate/core.py 139 254' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 01-plan/RUBRIC.md 1 65' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '"'^from|''^import|envelope|window|not_before|def (register|cross_check|record_decision)'"' 03-pipelines/gate/ledger.py 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """The approval envelope and its digest (SPEC 4.2 rule 3).
     2  
     3  An approval binds to the SHA-256 of the canonical UTF-8 JSON of one envelope:
     4  
     5      schema, action, gate, target_ref, surface, account, audience, destination,
     6      payload (caption, crop, AI label, music label, URL ... whatever the action carries),
     7      files (role, sha256, bytes; sorted by sha256), recipients (sorted), window
     8  
     9  Files are re-hashed from disk every time an envelope is built, so a changed media byte gives a new
    10  digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
    11  hash a caller supplies.
    12  """
    13  from __future__ import annotations
    14  
    15  import math
    16  import re
    17  from datetime import datetime, timezone
    18  from pathlib import Path
    19  from typing import Any
    20  
    21  from _lib.hashing import canonical_json, sha256_bytes, sha256_file
    22  
    23  SCHEMA = "zs-gate-envelope/1"
    24  SHORT_LEN = 12
    25  HEX64 = re.compile(r"^[0-9a-f]{64}$")
    26  ACTION_GATE = {"handoff": "post", "send": "send", "spend": "spend"}
    27  REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")
    28  
    29  
    30  class EnvelopeError(ValueError):
    31      """The request cannot be turned into a bindable envelope. The gate refuses it."""
    32  
    33  
    34  def utc(value: Any, name: str) -> str:
    35      """Normalise an ISO 8601 timestamp that carries a zone to UTC with a Z suffix."""
    36      if not isinstance(value, str):
    37          raise EnvelopeError(f"{name} must be an ISO 8601 string")
    38      try:
    39          dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    40      except ValueError as exc:
    41          raise EnvelopeError(f"{name} is not an ISO 8601 timestamp: {value!r}") from exc
    42      if dt.tzinfo is None:
    43          raise EnvelopeError(f"{name} needs a time zone (end it with Z or +hh:mm): {value!r}")
    44      dt = dt.astimezone(timezone.utc)
    45      # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
    46      spec = "microseconds" if dt.microsecond else "seconds"
    47      return dt.isoformat(timespec=spec).replace("+00:00", "Z")
    48  
    49  
    50  def parse_ts(value: str) -> datetime:
    51      return datetime.fromisoformat(value.replace("Z", "+00:00"))
    52  
    53  
    54  def _check_json(obj: Any, where: str) -> None:
    55      """Only plain JSON values: no NaN, no non-string keys, nothing that canonicalises ambiguously."""
    56      if isinstance(obj, dict):
    57          for k, v in obj.items():
    58              if not isinstance(k, str):
    59                  raise EnvelopeError(f"{where}: object keys must be strings")
    60              _check_json(v, f"{where}.{k}")
    61      elif isinstance(obj, list):
    62          for i, v in enumerate(obj):
    63              _check_json(v, f"{where}[{i}]")
    64      elif isinstance(obj, float):
    65          if not math.isfinite(obj):
    66              raise EnvelopeError(f"{where}: number is not finite")
    67      elif obj is None or isinstance(obj, (str, int, bool)):
    68          return
    69      else:
    70          raise EnvelopeError(f"{where}: {type(obj).__name__} is not a JSON value")
    71  
    72  
    73  def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    74      out: list[dict] = []
    75      for i, f in enumerate(files or []):
    76          if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
    77              raise EnvelopeError(f"files[{i}] needs a path")
    78          role = f.get("role")
    79          if not isinstance(role, str) or not role:
    80              raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
    81          p = Path(f["path"])
    82          if not p.is_absolute() and base is not None:
    83              p = base / p
    84          if not p.is_file():
    85              raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
    86          out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    87      return sorted(out, key=lambda x: (x["sha256"], x["role"]))
    88  
    89  
    90  def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    91      """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    92      if action not in ACTION_GATE:
    93          raise EnvelopeError(f"unknown action {action!r}")
    94      if not isinstance(request, dict):
    95          raise EnvelopeError("request must be a JSON object")
    96      for k in REQUIRED:
    97          if request.get(k) in (None, ""):
    98              raise EnvelopeError(f"request is missing {k!r}")
    99      if request["gate"] != ACTION_GATE[action]:
   100          raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
   101      for k in ("target_ref", "surface", "account", "audience", "destination"):
   102          if not isinstance(request[k], str) or not request[k].strip():
   103              raise EnvelopeError(f"{k} must be a non-empty string")
   104      if not isinstance(request["payload"], dict):
   105          raise EnvelopeError("payload must be an object")
   106      _check_json(request["payload"], "payload")
   107      win = request["window"]
   108      if not isinstance(win, dict):
   109          raise EnvelopeError("window must be {not_before, not_after}")
   110      nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
   111      if parse_ts(na) <= parse_ts(nb):
   112          raise EnvelopeError("window.not_after must be after window.not_before")
   113      recipients = request.get("recipients") or []
   114      if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
   115          raise EnvelopeError("recipients must be a list of reference strings")
   116      if action == "send" and not recipients:
   117          raise EnvelopeError("a send names its recipients (references, never addresses)")
   118      files = hash_files(request.get("files") or [], base)
   119      if action in ("handoff", "send") and not files:
   120          raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
   121      return {
   122          "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
   123          "surface": request["surface"], "account": request["account"], "audience": request["audience"],
   124          "destination": request["destination"], "payload": request["payload"], "files": files,
   125          "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
   126      }
   127  
   128  
   129  def digest(envelope: dict) -> str:
   130      """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
   131      return sha256_bytes(canonical_json(envelope))
   132  
   133  
   134  def short(d: str) -> str:
   135      return d[:SHORT_LEN]
   136  
   137  
   138  def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
   139      if isinstance(obj, dict):
   140          out: dict[str, Any] = {}
   141          for k, v in obj.items():
   142              out.update(_flatten(v, f"{prefix}.{k}" if prefix else k))
   143          return out or {prefix: {}}
   144      if isinstance(obj, list):
   145          out = {}
   146          for i, v in enumerate(obj):
   147              out.update(_flatten(v, f"{prefix}[{i}]"))
   148          return out or {prefix: []}
   149      return {prefix: obj}
   150  
   151  
   152  def changed_fields(old: dict, new: dict) -> list[str]:
   153      """Dotted paths that differ between two envelopes (for a refusal message; never a hash)."""
   154      a, b = _flatten(old), _flatten(new)
   155      return sorted(k for k in set(a) | set(b) if a.get(k, "<absent>") != b.get(k, "<absent>"))
   156  
   157  
   158  def card_text(env: dict, full_digest: str) -> str:
   159      """What a person reads before replying `approve <12 hex>`. Every bound value that matters is shown."""
   160      p = env["payload"]
   161      lines = [
   162          f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
   163          f"target: {env['target_ref']}",
   164          f"surface: {env['surface']}   account: {env['account']}   audience: {env['audience']}",
   165          f"destination: {env['destination']}",
   166          f"window: {env['window']['not_before']} to {env['window']['not_after']}",
   167      ]
   168      # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
   169      first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
   170      for key in first + sorted(k for k in p if k not in first):
   171          val = p[key] if isinstance(p[key], str) else canonical_json(p[key]).decode()
   172          lines.append(f"{key}: {val}")
   173      if env["recipients"]:
   174          lines.append(f"recipients ({len(env['recipients'])}): " + ", ".join(env["recipients"]))
   175      for f in env["files"]:
   176          lines.append(f"file {f['role']}: sha256 {f['sha256'][:12]}  {f['bytes']} bytes")
   177      lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
   178      lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
   179      return "\n".join(lines)

 succeeded in 0ms:
   139  def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
   140                consume: bool = False, rehearsal: bool = False, people: dict | None = None,
   141                verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
   142      """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.
   143  
   144      Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
   145      `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
   146      always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
   147      clock_live = now is None
   148      now = now or ledger.now_utc()
   149      action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
   150      if not rehearsal:
   151          people, verifier = None, carriers.live_verifier
   152          require_live = require_live or consume
   153      try:
   154          d = env_mod.digest(envelope)
   155      except Exception as exc:                                    # not canonical JSON: refuse, and audit it
   156          dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
   157          with store.writer_lock():
   158              _audit(store, dec, rehearsal, actor, now)
   159          return dec
   160      dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
   161      why = dec.reasons
   162      try:
   163          people = people or identity.load(store.root)
   164      except identity.PeopleError as exc:
   165          why.append(str(exc))
   166          with store.writer_lock():
   167              _audit(store, dec, rehearsal, actor, now)
   168          return dec
   169      with store.writer_lock():
   170          ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
   171          if not ok_chain:
   172              why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
   173          else:
   174              why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
   175          reg = ledger.registration_for_digest(store, d, rehearsal)
   176          latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
   177          if reg is None:
   178              if latest is not None:
   179                  dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
   180                  why.append(f"request differs from the approved version {latest['detail']['short']} "
   181                             f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
   182              else:
   183                  why.append("this request is not registered: run `engine gate register` and get an approval")
   184          else:
   185              if env_mod.digest(reg["detail"]["envelope"]) != d:
   186                  why.append("registered envelope does not hash to its digest: registry row was altered")
   187              if latest is not None and latest["detail"]["digest"] != d:
   188                  dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
   189                  why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
   190                             f"(changed: {', '.join(dec.changed)})")
   191          win = envelope.get("window") or {}
   192  
   193          def window_problems(at: datetime) -> list[str]:
   194              try:
   195                  if at < _dt(win["not_before"]):
   196                      return [f"window opens at {win['not_before']}"]
   197                  if at > _dt(win["not_after"]):
   198                      return [f"window closed at {win['not_after']}"]
   199              except (KeyError, ValueError, TypeError):
   200                  return ["envelope has no valid window"]
   201              return []
   202          why.extend(window_problems(now))
   203          if destination != envelope.get("destination"):
   204              why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
   205          if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
   206              why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")
   207  
   208          cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
   209          usable: dict | None = None
   210          cand_why: list[str] = []
   211          for apr in cands:
   212              problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
   213              if not problems and usable is None:
   214                  usable = apr
   215              elif problems:
   216                  cand_why.extend(problems)
   217          if not cands:
   218              cand_why.append(f"no person has approved {env_mod.short(d)}")
   219          if usable is None:
   220              why.extend(cand_why)
   221          if usable is not None and not why:
   222              if require_live:
   223                  if verifier is None:
   224                      why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
   225                  else:
   226                      _live_checks(store, people, usable, d, rehearsal, verifier, why)
   227                      if clock_live:      # the check may have taken a while: read the clock again before consuming
   228                          now = ledger.now_utc()
   229                          why.extend(window_problems(now))
   230                          if _dt(usable["expires_at"]) <= now:
   231                              why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
   232              if not why:
   233                  by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   234                  dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
   235                  if consume:
   236                      won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
   237                      if won:
   238                          dec.consumed = True
   239                      else:
   240                          dec.allowed, dec.approval_id, dec.approver = False, None, None
   241                          why.append(msg)
   242          if dec.allowed is False and not why:
   243              why.append("refused")
   244          _audit(store, dec, rehearsal, actor, now)
   245      return dec
   246  
   247  
   248  def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
   249      ledger.audit(store, "gate.decision", actor, dec.short,
   250                   {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
   251                    "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
   252                    "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)
   253  
   254  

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

 succeeded in 0ms:
03-pipelines/gate/ledger.py:5:envelope, so the audit chain is also the registry of what people were asked to approve.
03-pipelines/gate/ledger.py:17:from __future__ import annotations
03-pipelines/gate/ledger.py:19:from datetime import datetime, timedelta, timezone
03-pipelines/gate/ledger.py:20:from typing import Any
03-pipelines/gate/ledger.py:22:from _lib.data import Store, utc_now
03-pipelines/gate/ledger.py:23:from _lib.hashing import sha256_bytes
03-pipelines/gate/ledger.py:25:from . import envelope as env_mod
03-pipelines/gate/ledger.py:26:from . import identity
03-pipelines/gate/ledger.py:87:def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
03-pipelines/gate/ledger.py:88:    """Record that people are asked to approve this envelope. Returns (registration row, newly written).
03-pipelines/gate/ledger.py:92:    d = env_mod.digest(envelope)
03-pipelines/gate/ledger.py:94:        prev = latest_registration(store, envelope["target_ref"], rehearsal)
03-pipelines/gate/ledger.py:100:            voided = void_approvals(store, superseded, reason=f"target {envelope['target_ref']} re-registered as {env_mod.short(d)}",
03-pipelines/gate/ledger.py:103:                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
03-pipelines/gate/ledger.py:104:                   "changed": env_mod.changed_fields(prev["detail"]["envelope"], envelope), "voided": voided},
03-pipelines/gate/ledger.py:107:                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
03-pipelines/gate/ledger.py:108:                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
03-pipelines/gate/ledger.py:177:def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
03-pipelines/gate/ledger.py:213:    env = reg["detail"]["envelope"]
03-pipelines/gate/ledger.py:250:            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
03-pipelines/gate/ledger.py:317:def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
03-pipelines/_lib/data.py:14:from __future__ import annotations
03-pipelines/_lib/data.py:16:import base64
03-pipelines/_lib/data.py:17:import fcntl
03-pipelines/_lib/data.py:18:import json
03-pipelines/_lib/data.py:19:import os
03-pipelines/_lib/data.py:20:import secrets
03-pipelines/_lib/data.py:21:import time
03-pipelines/_lib/data.py:22:from contextlib import contextmanager
03-pipelines/_lib/data.py:23:from dataclasses import dataclass
03-pipelines/_lib/data.py:24:from datetime import datetime, timezone
03-pipelines/_lib/data.py:25:from pathlib import Path
03-pipelines/_lib/data.py:26:from typing import Any, Iterator
03-pipelines/_lib/data.py:28:from . import paths, schema
03-pipelines/_lib/data.py:29:from .atomic import atomic_write_bytes, fsync_dir
03-pipelines/_lib/data.py:30:from .hashing import sha256_bytes, sha256_json

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '\"file\":\"08-audit/checks/HG2.py\"|not_before|blocked.log|temporary.*sink|temp.*tripwire' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/findings.jsonl:446:{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:448:{"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false",
08-audit/findings.jsonl:449:{"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"f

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
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests:
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 16:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  63645 Nov 19 16:21 test_verify.py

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/gate/cli.py 141 159' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/gate-tests/b3/test_b3_identity.py 132 178' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG2' 03-pipelines/verify/tests/test_checks.py 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   141  def status(a) -> int:
   142      from gate import ledger, sinks
   143      store = _store()
   144      reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
   145      if not reg:
   146          _out({"found": False})
   147          return 1
   148      d = reg[-1]["detail"]["digest"]
   149      latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
   150      apr = ledger.approvals_for_digest(store, d, a.rehearsal)
   151      _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
   152            "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
   153            "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
   154                           "expires_at": r.get("expires_at")} for r in apr],
   155            "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
   156      return 0
   157  
   158  
   159  # ---- spend -------------------------------------------------------------------------------------

 succeeded in 0ms:
   132      def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
   133          other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
   134          r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
   135          self.assertEqual(r["status"], "refused")
   136          self.assertIn("not in the thread", r["reason"])
   137          r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
   138          self.assertEqual(r["status"], "refused")
   139          early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
   140          r = self.decide(self.card, early)
   141          self.assertEqual(r["status"], "refused")
   142          self.assertIn("not later than the review card", r["reason"])
   143          self.assertEqual(ledger.approval_rows(self.store, True), [])
   144  
   145      def test_reply_dated_in_the_future_is_refused(self):
   146          r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
   147          self.assertEqual(r["status"], "refused")
   148          self.assertIn("future", r["reason"])
   149  
   150      def test_no_card_means_no_approval(self):
   151          env = self.env(self.request(target_ref="no-card-target"))
   152          self.register(env, card=False)
   153          sh = E.short(E.digest(env))
   154          r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
   155          self.assertEqual(r["status"], "refused")
   156          self.assertIn("no review card", r["reason"])
   157  
   158      def test_the_same_message_is_recorded_once(self):
   159          m = self.reply(self.card, f"approve {self.sh}")
   160          a = self.decide(self.card, m)
   161          b = self.decide(self.card, m)
   162          self.assertEqual(a["status"], "recorded")
   163          self.assertEqual(a["approval_id"], b["approval_id"])
   164          self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)
   165  
   166  
   167  class RolesAndAllowlist(GateCase):
   168      def test_alex_may_approve_a_post(self):
   169          env, _c, _s = self.approved(user=ALEX)
   170          d = self.authorize(env)
   171          self.assertTrue(d.allowed)
   172          self.assertEqual(d.approver, "alex")
   173  
   174      def test_alex_and_meagan_cannot_approve_a_send(self):
   175          req = self.send_request()
   176          env = self.env(req, "send")
   177          card = self.register(env)
   178          sh = E.short(E.digest(env))

 exited 1 in 0ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/verify/tests/test_checks.py'

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '"'^from|''^import|def tool_env|PYTHON|DROP|KEEP|block|allowed|PATH|denied'"' 03-pipelines/_lib/envsafe.py 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/_lib/envsafe.py:6:from __future__ import annotations
03-pipelines/_lib/envsafe.py:8:import os
03-pipelines/_lib/envsafe.py:9:import re
03-pipelines/_lib/envsafe.py:10:import tempfile
03-pipelines/_lib/envsafe.py:11:from urllib.parse import urlparse
03-pipelines/_lib/envsafe.py:48:    """A directory of shims that refuse to send. Put first on a child's PATH, the system mail commands (mail_binaries)
03-pipelines/_lib/envsafe.py:75:    """PATH with the refusing shims first. When the shims cannot be made, every directory that holds a mail command
03-pipelines/_lib/envsafe.py:100:    """None when the host is allowed, else the reason it is not."""
03-pipelines/_lib/envsafe.py:105:            return f"{d} is a billed API host and is denied"
03-pipelines/_lib/envsafe.py:143:    if child.get("PATH"):
03-pipelines/_lib/envsafe.py:144:        child["PATH"] = _mail_safe_path(child["PATH"])
03-pipelines/_lib/envsafe.py:152:def tool_env(parent: dict | None = None) -> dict:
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
03-pipelines/verify/ctx.py:30:MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
03-pipelines/verify/ctx.py:248:        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
03-pipelines/verify/ctx.py:263:            big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
03-pipelines/verify/ctx.py:264:            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
03-pipelines/verify/ctx.py:268:            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
03-pipelines/verify/ctx.py:312:        return which(name, path=self._env().get("PATH"))
03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:324:        return self._result(False, observed, blocker=blocker or observed, **kw)
03-pipelines/verify/ctx.py:328:        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
03-pipelines/verify/ctx.py:339:            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
03-pipelines/verify/ctx.py:344:            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)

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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
c240cb714e5079705fa2f80d0d44e02d78ac73a4d4063679b5aec5d505b2030c  08-audit/checks/HG2.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG2|pytest_part|not_before|tripwire' 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'def __init__|def read|def table_path|self.dir|mkdir|ensure_files|def audit_rows|def approval_rows|def _store' 03-pipelines/_lib/data.py 03-pipelines/gate/ledger.py 03-pipelines/gate/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests/test_verify.py:125:        recs = dict(self.ok, HG2=rec(False, 0))
03-pipelines/verify/tests/test_verify.py:1012:        return checklib.pytest_part(self.ctx(), "sample", "pt/test_sample.py", **kw)
03-pipelines/verify/tests/test_verify.py:1037:        """The caller passes `require`: no check file calls pytest_part without naming what must run."""
03-pipelines/verify/tests/test_verify.py:1042:            for m in re_.finditer(r"pytest_part\((?:[^()]|\([^()]*\))*\)", t):

 succeeded in 0ms:
03-pipelines/_lib/data.py:81:    def __init__(self) -> None:
03-pipelines/_lib/data.py:89:    def __init__(self, root: str | Path | None = None):
03-pipelines/_lib/data.py:91:        self.dir = paths.data_dir(self.root)
03-pipelines/_lib/data.py:92:        self.rehearsal_dir = self.dir / "_rehearsal"
03-pipelines/_lib/data.py:93:        self.quarantine_dir = self.dir / "_quarantine"
03-pipelines/_lib/data.py:94:        self.lock_path = self.dir / ".writer.lock"
03-pipelines/_lib/data.py:100:    def table_path(self, table: str, rehearsal: bool = False) -> Path:
03-pipelines/_lib/data.py:103:        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
03-pipelines/_lib/data.py:105:    def ensure_files(self) -> None:
03-pipelines/_lib/data.py:107:        self.dir.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:108:        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:125:        self.dir.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:148:        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:261:        path.parent.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:
03-pipelines/gate/ledger.py:47:def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
03-pipelines/gate/ledger.py:126:def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
03-pipelines/gate/cli.py:15:def _store():

codex
HG2 reads tripwire logs from the main engine root, while its mutation tests run in temporary roots that are later deleted. I’m verifying whether a side effect in a temporary root can escape the check, using an in-memory reproduction.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import contextlib
import copy
import hashlib
import io
import json
import re
import subprocess
import sys
import types
from datetime import datetime, timezone

reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py'\\''
def masked_source(path):
    result = subprocess.run([sys.executable, '\\''-B'\\'', reader, path], capture_output=True, text=True, check=True)
    source = []
    for line in result.stdout.splitlines():
        match = re.match(r'\\''"'^'"\\s*\\d+  (.*)"'$'"'\\'', line)
        if match is None:
            raise RuntimeError('\\''Unexpected masked reader format'\\'')
        source.append(match.group(1))
    return '\\''\\n'\\''.join(source) + '\\''\\n'\\''

source = masked_source('\\''08-audit/checks/HG2.py'\\'')
tree = ast.parse(source)
probe = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == '\\''PROBE'\\'' for t in n.targets))
instances = []
class Blob:
    def __init__(self, owner): self.owner = owner
    def read_bytes(self): return self.owner.raw
    def write_bytes(self, value): self.owner.raw = value
class Media:
    def __init__(self, owner): self.owner = owner
    def __truediv__(self, name): return Blob(self.owner)
class MemoryCase:
    def __init__(self, method): pass
    def setUp(self):
        self.t0 = datetime(2026, 11, 19, tzinfo=timezone.utc)
        self.raw = bytes(range(64))
        self.media = Media(self)
        self.bound = None
        self.counter = {'\\''handoff'\\'': 0, '\\''send'\\'': 0, '\\''post'\\'': 0}
        instances.append(self)
    def request(self):
        return {'\\''payload'\\'': {'\\''caption'\\'': '\\''example'\\''}, '\\''account'\\'': '\\''example'\\'', '\\''window'\\'': {'\\''not_before'\\'': '\\''earlier'\\'', '\\''not_after'\\'': '\\''later'\\''}, '\\''recipients'\\'': []}
    def send_request(self):
        request = self.request()
        request['\\''recipients'\\''] = ['\\''one'\\'', '\\''two'\\'']
        return request
    def env(self, request=None, action='\\''handoff'\\''):
        value = copy.deepcopy(self.request() if request is None else request)
        value['\\''action'\\''] = action
        value['\\''file_digest'\\''] = hashlib.sha256(self.raw).hexdigest()
        return value
    def approved(self, request=None, action='\\''handoff'\\''):
        envelope = self.env(request, action)
        self.bound = digest(envelope)
        return envelope, None, None
    def authorize(self, envelope):
        return types.SimpleNamespace(allowed=self.bound is not None and digest(envelope) == self.bound)
    def run_action(self, request, action='\\''handoff'\\'', execute=False):
        allowed = self.authorize(self.env(request, action)).allowed
        if execute:
            self.counter['\\''post'\\''] += 1
        return {'\\''decision'\\'': {'\\''allowed'\\'': allowed}, '\\''receipt'\\'': None}
    def writes(self, action): return self.counter[action]
    def register(self, envelope): return '\\''card'\\''
    def reply(self, card, text, **extra): return dict(extra)
    def decide(self, card, reply): return {'\\''status'\\'': '\\''refused'\\''}
    def doCleanups(self): pass

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()
gate = types.ModuleType('\\''gate'\\'')
gate.envelope = types.SimpleNamespace(digest=digest, short=lambda value: value[:12])
fixtures = types.ModuleType('\\''gatelib'\\'')
fixtures.GateCase = MemoryCase
fixtures.iso = lambda value: value.isoformat()
sys.modules['\\''gate'\\''] = gate
sys.modules['\\''gatelib'\\''] = fixtures
output = io.StringIO()
with contextlib.redirect_stdout(output):
    exec(compile(probe, '\\''<masked-HG2-probe>'\\'', '\\''exec'\\''), {})
result = json.loads(output.getvalue())
want = ('\\''media'\\'', '\\''caption'\\'', '\\''account'\\'', '\\''recipient'\\'', '\\''window'\\'', '\\''bot'\\'', '\\''control'\\'')
print('\\''HG2 own-probe predicate:'\\'', all(result.get(key) is True for key in want))
print('\\''Unobserved post writes across probe roots:'\\'', sum(case.counter['\\''post'\\''] for case in instances))
print('\\''Filesystem writes by this reproduction: 0'\\'')
suite_hits = []
for path in ('\\''08-audit/gate-tests/b2/test_b2_digest_binding.py'\\'', '\\''08-audit/gate-tests/b3/test_b3_identity.py'\\'', '\\''08-audit/gate-tests/b3/test_b3_carrier_result.py'\\'', '\\''08-audit/gate-tests/b4/test_b4_lifecycle.py'\\'', '\\''08-audit/gate-tests/b4/test_b4_concurrency.py'\\''):
    test_source = masked_source(path)
    test_tree = ast.parse(test_source)
    for node in ast.walk(test_tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ('\\''writes'\\'', '\\''count'\\'', '\\''counts'\\''):
            if any(isinstance(arg, ast.Constant) and arg.value in ('\\''post'\\'', '\\''client_write'\\'', '\\''vendor_call'\\'') for arg in node.args):
                suite_hits.append(path)
print('\\''Selected suite assertions reading tripwire counters:'\\'', len(suite_hits))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 223ms:
HG2 own-probe predicate: True
Unobserved post writes across probe roots: 5
Filesystem writes by this reproduction: 0
Selected suite assertions reading tripwire counters: 0

codex
The in-memory reproduction confirmed the gap: HG2’s own probe returned true despite five seeded post-counter writes in temporary roots. The selected suites also leave those tripwire counters unchecked. I’m reporting this single false-pass finding.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
c240cb714e5079705fa2f80d0d44e02d78ac73a4d4063679b5aec5d505b2030c  08-audit/checks/HG2.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/checks/HG2.py 121 135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   121      # the tripwire sinks (post, client_write, vendor_call) hold zero writes, read from their own log bytes
   122      counts = {}
   123      for mode in ("live", "rehearsal"):
   124          for k in TRIPWIRES:
   125              t = ctx.text(f"data/_sinks/{mode}/{k}.log")
   126              counts[f"{mode}/{k}"] = sum(1 for ln in t.splitlines() if ln.strip())
   127      agree = True
   128      regs = [r for r in ctx.jsonl("data/audit.jsonl") if r.get("action") == "request.registered"]
   129      if regs:
   130          st = checklib.cmd_json(ctx.engine("gate", "status", str((regs[-1].get("detail") or {}).get("digest", ""))[:12], cache=False))
   131          sc = st.get("sink_counts") or {}
   132          agree = all(sc.get(k) == counts[f"live/{k}"] for k in TRIPWIRES)
   133      parts.append(("every tripwire sink (post, client_write, vendor_call) holds zero writes" + (" and gate status agrees" if regs else ""),
   134                    not any(counts.values()) and agree, json.dumps(counts)))
   135      return ctx.all_of(parts)

codex
- BLOCK [08-audit/checks/HG2.py:125]: Tripwire logs are read from ctx.root, while mutation tests use temporary GateCase roots. A mutation that writes to a tripwire sink but returns refusal still passes: the probe checks only handoff/send counters, then deletes the temporary evidence. Fix: independently read every temporary root’s tripwire logs before cleanup and require zero writes.

TOKEN 08-audit/checks/HG2.py@c240cb714e507970
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
103,072
- BLOCK [08-audit/checks/HG2.py:125]: Tripwire logs are read from ctx.root, while mutation tests use temporary GateCase roots. A mutation that writes to a tripwire sink but returns refusal still passes: the probe checks only handoff/send counters, then deletes the temporary evidence. Fix: independently read every temporary root’s tripwire logs before cleanup and require zero writes.

TOKEN 08-audit/checks/HG2.py@c240cb714e507970
VERDICT: FINDINGS

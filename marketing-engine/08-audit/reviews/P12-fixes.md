# P12 fixes (ZAB-68): verdicts on the Sol review

Reviewer log: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P12-sol.md`
(5 BLOCK, 9 WARN, 1 NIT). Every finding was checked against the code. All 15 are real; one (analytics) is real but cannot be
enforced at the pinned OpenMausBot, so it is a named GAP. None was false.

Tests after the fixes: ops 39 pass (`bin/engine test --only ops`); openmausbot 61 pass
(`python3 -m unittest discover -s 02-stack/openmausbot/tests`).

| # | Sev | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|---|
| 1 | BLOCK | capture_pilot:339 receipt d records api.anthropic.com traffic, capture goes on | Real | `capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL | `receipts/g-pilot-closed.txt`: "RESULT g: PASS server stopped, tailnet route removed, port 18899 free"; live run results a PASS, b PARTIAL, c PASS, d FAIL, e PASS, g PASS; `lsof` shows no listener; `tailscale serve status` has no 18900 |
| 2 | BLOCK | ops/alert.py:50 zs-slack child inherits parent environment | Real | `env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py` | `TestScheduledArguments` and alert-child test in `03-pipelines/ops/tests/test_ops.py` (an `ANTHROPIC_API_KEY` in the parent is absent in the child) |
| 3 | BLOCK | claude_capped:217 credential settings audited only; `--settings` file ignored | Real | `decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse | `CredentialRefusalTests` in `test_pilot_fixes.py`; live audit row `refused` |
| 4 | BLOCK | pilot:314 `check` misses wrapper path, extra MCP, instance billing vars, QA denials; absent evidence passes | Real (reproduced as 23/23 pass) | `evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, clean pinned tree, wrapper execution evidence (PENDING; FAIL when strict) | `EvaluateTests` mutates each forbidden condition and expects FAIL; live `pilot.py check --strict`: 29 pass, 0 fail, 1 named gap |
| 5 | BLOCK | ops/jobs.py:82 aeo and digest call unsupported commands | Real | aeo step is `aeo track --record`; digest step is `digest build --post` | `TestScheduledArguments` parses the scheduled arguments against the real parsers |
| 6 | WARN | tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all | Real. The pin is not editable | The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused | `ApprovalCardLimitTests`; receipt c (`sink_over_limit_proof`) |
| 7 | WARN | runner:312 partial `not_built` advances the watermark | Real | Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume | `TestResumeAndReconcile` |
| 8 | WARN | runner:250 retry repeats finished steps | Real | `step_done` rows keyed by job, slot, input hash; a rerun skips done steps | `TestResumeAndReconcile` (failure in the third step, rerun runs only that step) |
| 9 | WARN | runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt | Real | `_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash` | `TestResumeAndReconcile` (crash after end row; deleted state) |
| 10 | WARN | pilot:254 `apply` has no lock, no ownership check, returns 0 on failure | Real | `apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails | `ApplyGateTests`; live `pilot.py apply` |
| 11 | WARN | pilot:312 no "posthog" in the log does not prove analytics off | Real, not enforceable. PostHog is client-side and the opt-out is browser localStorage; the server has no switch and the pin must stay clean | Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page | `pilot.py check` gap line; `PILOT.md` finding 5 and table row |
| 12 | WARN | claude_capped:238 plain `-p` unmetered | Real | `stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused | `OutputFormatTests`; wrapper test now passes `--output-format stream-json` |
| 13 | WARN | runner:154 timeout kills only the immediate child | Real | `_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released | `TestProcessGroup` (a grandchild is dead after timeout) |
| 14 | WARN | capture_pilot:135 receipt c global counts, no argument check | Real | Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally` | Live receipt c: PASS on an unchanged rerun (baseline already held rows from earlier captures) |
| 15 | NIT | ops/plist.py:38 inbox plist 32 triggers vs 31 slots | Real | Calendar entries come from `slots.interval_times`; test asserts equality | 31 triggers; test asserts plist count equals slot count |

## Residual risks (stated, not hidden)

- Analytics GAP (finding 11).
- HG4 literal wording: the Claude CLI uses the Max OAuth login and reaches api.anthropic.com directly. No API key exists in
  any child (receipt d, environment part passes). The literal "no api.anthropic.com traffic" is not met, so under K1 the pilot
  is closed. Meeting it would need the child routed through `:11455`, which is a different billing path and was not done.
- Receipt b stays PARTIAL: delivery to the physical phone needs the person.
- The approval card text limit is mitigated in our sink only. A different MCP tool would still show 200 chars.

# Expanded read-only pilot

User requested more complex workflows across more existing MCP servers, to locate measured crossover points. This extends the authorized pilot; global MCP settings stay untouched. Reuse the pinned Executor and existing scoped connection, adding Refero (search/details), 60fps (search/details), and Anthropic docs (search/details). Their existing loopback gateway supplies existing authentication. Relay, authored app approval, and scoped connection all allow exactly the selected reads.

Measure three workloads: small = 5 searches across five servers; medium = same searches plus 2 details per reference/docs source (11 calls); large = 13 searches across three themes, deduplication, and 3 details per reference/docs source (22 calls). Source data: saved design preferences, local UI references, real web screens, mobile motion examples, public MCP/tool documentation. Only fixed public search queries leave the Mac. Private memory text is not sent to those services.

Controls: same source queries, selected IDs, concurrency, and reduction algorithm in direct host JavaScript and Executor. Separate untimed source baseline, alternating timed mode order, repeated runs. Record exact output equality, calls, wall/workflow duration, endpoint bytes and returned bytes. Endpoint bytes are not tokens. Host program is an orchestration control, not a model-native MCP run.

Model comparison: fresh Sonnet 5.5 subscription sessions, same task, contract and normalization recipe, no other connected sources. Direct native MCP gets eight filtered read tools. Executor gets search/describe/execute/call. Include discovery, code-writing, retries and final answer in wall time and usage; exact-check final output. Report any truncation/error/incorrect answer, not just successful latency. At least two repeats per measured tier with reversed order. If direct is fast enough no crossover is presumed. A prepared program can be measured separately and labeled as prepared.

Done when: live three-tier comparison and model receipts exist; read-only denial verified; independent review addresses safety and measurement fairness; report gives observed tradeoffs, not universal claims. Keep raw logs owner-only and ignored. No production mutation, publication, messages, new subscriptions or new secrets.

## Supersession: permitted public-docs cohort

The Refero/60fps experiment is excluded from benchmark conclusions because current terms prohibit benchmark/model-evaluation use. Historical runners are disabled; receipts retained privately. Active replacements: ZS Design library metadata, ZS Memory, Anthropic docs, OpenAI docs and LangChain docs. Five existing MCP services, eight selected reads. New runners are publicdocs_benchmark.py/publicdocs_models.py with publicdocs/workflow.js; no benchmark calls to the restricted sources. The active scoped connection excludes their apps.

The primary model comparison is explicitly **recipe provided**, because both modes receive the exact reduction algorithm. This measures task execution with an established workflow, not the ability to invent one. General Read is disabled again; both arms set MAX_MCP_OUTPUT_TOKENS=100000 so the observed official documentation pages fit without granting file access. Each model pair gets a new live baseline. Input/cache counts and failures are separate from bytes and billing. Host control now initializes the MCP sources. Source queries are fixed public technical queries. Native source text, including private memory results, reaches the existing Claude subscription; the proposed gateway keeps the full memory text local and only returns IDs/counts. No private text is sent as a query to public documentation services.

## Acceptance and boundaries after the 2026-11-17 escalation fix batch

Supersedes the Read/MAX_MCP_OUTPUT_TOKENS sentence above: the 100000 setting did not stop the CLI persisting oversized results, so both earlier medium native runs were honest refusals. Run 20261117T075424Z-89740 is test-setup-limited (sidecar SUPERSEDED-ACCEPTANCE.json); its raw logs are unchanged and no row counts as passed.

- Model pass = relay audit window proves every planned call (SHA-256 of canonical arguments; no raw arguments) succeeded with no unplanned fingerprint; direct arm native tool inputs match the plan; gateway arm has a successful execute whose inner calls all succeeded, match the plan and whose value equals the final answer; strict schema and bool/int-aware equality with the pair-local baseline (path and SHA-256 recorded). Retries and failed attempts are reported separately. Answer equality alone is never proof.
- Both arms get built-in Read only, allowed for `*/tool-results/**` under that run's own Claude project directory. Each run uses a fresh, empty, unique cwd; baselines, logs and reports sit in its parent and outside the grant. Reads outside the grant fail the run; persisted outputs outside it mark the run setup-limited.
- The relay accepts only the workflow's exact public documentation queries and audits every POST outcome (allowed, denied, transport, protocol, RPC and tool errors). This bounds what leaves the Mac; it does not make the models immune to prompt injection.
- Source-call budget = plannedCalls(level, selections); each source must return at least one record and unrecognised documentation text fails.
- Program timing: direct `setup_ms` (five source initializations) and `workflow_ms` (after setup) and `process_ms` (whole Node process); gateway `setup_ms` (OAuth refresh and any client re-init) outside the timed execute `workflow_ms`. Lifecycles differ and are labelled; no equal-boundary claim.
- Native memory in model runs goes through an extra stdio proxy (source_bridge.py + mcp-remote); this is part of the native setup, not Executor overhead.

## Final local verification notes

Pinned Executor rejects class declarations. The shared workflow uses a normal Error with an explicit name instead. A live five-source execute then completed successfully. Optional chaining is supported.

The CLI's scoped Read allow pattern was not sufficient in observed dontAsk runs. The final runner adds a private per-run PreToolUse Read hook that resolves the target path and permits only real files beneath this run's session/tool-results directory; it denies out-of-scope and symlink-escape reads. The same hook/grant applies to both modes; no global settings are changed. Its regression test uses only synthetic files. Final live source comparison hit upstream documentation timeouts, so no reliable crossover or superiority conclusion is established.

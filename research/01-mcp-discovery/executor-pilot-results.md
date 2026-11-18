# Executor local pilot results

November 16, 2026. Live local installation and read-only evaluation.

**Installed and working:** Executor at [localhost:4400](http://localhost:4400/org/executor/connect), connected to the existing ZS Design and ZS Memory MCP servers. The pilot exposes only `search_library` and `search_memory`. Global MCP settings are unchanged.

**Recommendation:** keep this scoped pilot available, but keep direct MCP as the default for these two small tools. Executor reduced returned payloads, while its discovery, result-shape probing and extra execution turns increased total model work in this test.

## Deterministic live comparison

Three workflows, three repetitions per mode. Each compared the same source queries and exact sorted IDs/references and counts against a separate, untimed direct-source baseline. All **27 final-run samples matched**. Times below are per-workflow medians in milliseconds; JSON response bytes include MCP result wrappers and are not model tokens. The direct payload contains full source results; Executor returns the reduced IDs/counts, so these byte figures measure this workflow's reduction, not symmetric protocol overhead.

| Workflow | Direct sequential | Direct parallel | Executor code | Direct response bytes | Executor response bytes |
|---|---:|---:|---:|---:|---:|
| Design references + saved design preferences | 348.0 ms | 302.6 ms | 502.4 ms | 29,921 | 1,087 |
| Jewelry references + “High Frequency” memory lookup | 287.6 ms | 228.8 ms | 403.1 ms | 4,740 | 754 |
| No-match library query + memory results | 259.6 ms | 186.9 ms | 369.6 ms | 24,519 | 785 |

The project memory lookup returned no matches under the existing Codex memory scope; both routes agreed. A missing result was treated as missing, not filled from another source. The design workflow returned five library references and nine memory records. Large intermediate results stayed inside Executor's execution environment when using the verified composition program.

## Same-model comparison

The same Sonnet 5.5 model completed the design workflow twice per mode using subscription OAuth. The direct baseline offered only the two permitted search operations to the model. Each run used a fresh conversation. Result IDs/counts matched the deterministic source check in all four final answers.

| Mode | Wall time, two runs | Total input + cache tokens, two runs | Output tokens, two runs | Model tool calls |
|---|---|---|---|---|
| Direct MCP | 18.93 s / 15.72 s | 14,813 / 14,813 | 1,006 / 1,039 | 2 / 2 |
| Executor | 24.23 s / 26.70 s | 43,335 / 52,529 | 1,390 / 1,953 | 5 / 6 |

These token totals add the CLI's input, cache creation, and cache read counters across the run. They measure reported processing, not new billed input or subscription charges. Cache states differed, so this is not a dollar-cost comparison.

The gateway model first inspected result shapes, then re-fetched data to finish its answer. One run recovered from `Cannot access a property on a non-object value`. Across those runs it made six/eight source calls rather than two. This is a real usability cost: remote MCP results are nested wrappers, and server-side execution does not retain arbitrary variables across calls. The verified program in `execution/benchmark.py` handles those wrappers and completes the composition in one execution.

This was a small, uncoached usability pilot, not an optimized Code Mode benchmark. A supplied workflow or explicit output contract could remove those probes; that improvement has not been measured here. Larger tool catalogs or multi-step joins may produce a different result.

## Read-only checks and installation

- The scoped gateway's search listed exactly the two selected source operations and no unavailable apps.
- A call to the memory write-tool name returned `UnknownTool` with **zero inner tool calls**.
- All 21 automated checks passed, covering relay filtering, allowed reads, denied writes, invalid queries, loopback routing, concurrent refresh, rotated-token recovery, redirect refusal and benchmark answer validation.
- A live OAuth refresh succeeded; the renewed credential still listed exactly two source operations.
- The client launcher completed a fresh MCP initialization and tool discovery after the authentication fixes.
- Source credentials and local owner login are held in ZS Vault/Executor's encrypted account storage. No secret values appear in project files, client configs, or command arguments.
- Both listeners bind loopback only. Executor uses a pinned image and persistent Docker volume; a launch agent runs the local relay. No production records, memory records, library entries, or messages were changed.

Location: `/Users/zero-suminc./projects/services/executor-pilot`. The README contains start, verification, reproduction and stop commands. The local owner login is saved as ZS Vault entry `executor_local`; the scoped OAuth credential is `executor_local_pilot_oauth`. Start an isolated client with:

```bash
claude --strict-mcp-config --mcp-config /Users/zero-suminc./projects/services/executor-pilot/mcp-pilot.json
```

The bridge uses one bearer per process. Restart a session that outlives its token and receives HTTP 401. Refreshes are serialized and verified in Vault, with a recovery entry for a failed canonical save; a complete Vault write outage or process death before persistence can still require reauthorization. Executor encrypts credential fields, but the Docker volume also holds the keys and is not itself encrypted by this setup. Private host access is enabled for the container; review that setting before adding apps.

An independent review found authentication durability and measurement-harness issues; those were fixed and verified. The requested four-lane escalation returned one completed audit (DeepSeek); Sol and Grok timed out, and Carbon failed during startup. Those unavailable lanes are not counted as clean reviews.

An earlier exploratory execution failed before a useful error receipt was captured. Two later 27-row sets agreed with the sources; the first used three of its rows as baselines, and the final set used separate baselines. The four saved model logs were parsed again after the harness fixes and all passed. Agreement validates routing and transformation against those source records, not the business truth of the records. This report preserves the exploratory gap and recovered model parsing error; it does not claim error-free reliability. No dollar savings or production-readiness conclusion is established.

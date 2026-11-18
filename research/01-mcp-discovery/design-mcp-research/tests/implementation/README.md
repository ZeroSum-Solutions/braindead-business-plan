# Executor local read-only pilot

Local dashboard: http://localhost:4400/org/executor/connect

The active scoped connection uses **five existing MCP servers and eight read operations**: ZS Design library search, ZS Memory search, Anthropic docs search/detail, OpenAI docs search/detail and LangChain docs search/detail. The public-doc query set is fixed by the pilot relay; all other source tools are excluded. Source authentication uses existing connections. Global MCP settings are unchanged.

Refero and 60fps were tried in an initial expansion before their terms were checked. Their terms prohibit benchmark/model-evaluation use. Those results are excluded, both historical expanded benchmark runners fail closed, and their apps are removed from this scoped connection. The app source remains for ordinary authorized reference-research use, which is a different use. See `docs/evidence/restricted-source-exclusion.md`.

Current reproduction:

```bash
cd /Users/zero-suminc./projects/services/executor-pilot
python3 -m unittest discover -s execution -p 'test_*.py'
python3 execution/publicdocs_benchmark.py --levels small medium --repeats 2
python3 execution/publicdocs_models.py --levels medium --repeats 2
```

The program control shares its workflow with Executor. It records source initialization separately from workflow/process time, and labels unequal connection lifecycles. The model comparison uses fresh Sonnet 5.5 subscription sessions, a recipe provided equally to both modes, and a Read grant restricted to that run's own persisted tool-result files. Acceptance checks strict output shape/equality, actual source-call argument hashes and outcomes, and a successful matching execute for the gateway. Source failures, mismatches and setup-limited outputs are failures; old logs are never relabeled as passing after a fix. A raised MCP output-token variable did not prevent persisted result files in the installed CLI.

Private receipts are under `.tmp/publicdocs-runs/` and `.tmp/publicdocs-models/`. The original scripts below are historical two-source reproductions; the initial five-source Refero/60fps scripts are disabled. The current research dossier is `/Users/zero-suminc./Documents/Codex/2026-11-16/can-x20-2/outputs/design-mcp-research/`.

The initial pinned Docker self-host and loopback relay connected the existing ZS Design and ZS Memory MCP servers. That initial scope exposed only `search_library` and `search_memory`. The expanded scope above now applies. All other operations and events remain excluded. Existing global MCP configurations are unchanged.

## Start and verify

```bash
docker compose -f /Users/zero-suminc./projects/services/executor-pilot/compose.yaml up -d
curl --fail http://localhost:4400/health
curl --fail http://127.0.0.1:14465/health
launchctl print gui/$(id -u)/com.zs.executor-pilot-relay
```

The relay launch agent is installed at `/Users/zero-suminc./Library/LaunchAgents/com.zs.executor-pilot-relay.plist`; the tracked template is under `launchd/`. The relay starts at user login. Docker restarts Executor when Docker is running. This setup does not add a new Docker login item or modify another service. Host-side source services must already be running.

The dashboard owner login is `devszerosum@gmail.com`; ZS Vault entry `executor_local` holds its generated password. The scoped connection's OAuth tokens are in `executor_local_pilot_oauth`. `execution/serve_mcp.py` reads that entry and refreshes it before launch whenever the access token would not outlive one model run (210 s) plus a 60 s startup margin; it refuses a refresh that still yields a shorter lifetime. It supplies the bearer through an environment variable to the installed MCP bridge and connects only to the fixed resource URL below. Tokens never appear in process arguments, logs or tracked files.

Live-session expiry: the bridge keeps the launch-time bearer for its whole life and does not refresh it. A session that outlives the access token receives HTTP 401 and must be restarted; the next launch refreshes.

Refresh safety (`execution/mcp_client.py`): one refresh at a time across processes (private lock file `.tmp/oauth-refresh.lock`, bundle re-read under the lock); token-endpoint and MCP redirects are refused, so a bearer never leaves its fixed loopback URL. A rotated bundle is saved with three verified attempts (write, then read back and compare). If the canonical entry stays unwritable, the bundle goes to Vault entry `executor_local_pilot_oauth_recovery`, which the next call promotes and deletes. Residual risk: if Vault rejects both entries, or the process dies between the token response and the save, the rotated refresh token is lost and the connection needs reauthorization in the dashboard. Nothing writes tokens to plaintext files.

The source memory account uses the existing Codex token, kept in Executor's encrypted credential fields. The relay forwards that credential only to ZS Memory. This is not a new token on the memory service.

## Use the scoped connection

The ready client config is `/Users/zero-suminc./projects/services/executor-pilot/mcp-pilot.json`. It starts a scoped MCP bridge, not an unrestricted management connection. For example:

```bash
claude --strict-mcp-config --mcp-config /Users/zero-suminc./projects/services/executor-pilot/mcp-pilot.json
```

Read-only resource URL: `http://localhost:4400/mcp?connection=executor-readonly-pilot`.

`mcp-direct.json` is the baseline configuration for the same sources. Do not use it as a read-only boundary by itself: the model benchmark supplies explicit permission allowlists and excludes the other source tools.

## Reproduce the checks

```bash
cd /Users/zero-suminc./projects/services/executor-pilot/execution
python3 -m unittest -q test_readonly_relay test_oauth_refresh test_benchmarks
python3 benchmark.py
python3 model_benchmark.py
python3 model_benchmark.py --analyze ../.tmp/model-runs   # re-check saved logs; no model calls
```

The synthetic relay tests prove catalog filtering, allowed reads, canonical upstream Host routing, invalid-argument refusal, and no upstream dispatch on denied writes/methods. The live benchmark compares IDs/counts and response bytes across three tasks and three transport modes. Each run writes a new private directory `.tmp/benchmark-runs/<UTC time>-<pid>/` (receipt, partial rows, and a sanitized `failure.json` with stage, mode and exception class only). Each task first takes one untimed direct-source baseline; every timed sample must equal it, and every Executor sample must make exactly the two allowed inner calls. `endpoint_payload_bytes` counts the serialized MCP responses the caller received; `returned_value_bytes` counts the reduced result. Both are payload proxies, not token or dollar measurements.

`model_benchmark.py` runs the same task twice per mode using Sonnet 5.5 through Claude subscription OAuth, in a new private directory `.tmp/model-runs/<UTC time>-<pid>/`. It records a live direct-source baseline first, then parses each stream log: final JSON answer (exact equality with the baseline), tool calls against the mode allowlist, turns and reported usage. `--analyze DIR` does the same for saved logs without calling a model and writes a new file under `.tmp/model-analysis/`. Raw stream logs contain tool results, including private memory text; they stay in ignored, owner-only `.tmp/`.

Important result: the complete repeated transport set matched on all 27 samples, and the denied mutation probe had no inner calls. Executor returned fewer endpoint-payload bytes (a proxy, not tokens), but direct parallel calls were faster. In that first receipt (`.tmp/benchmark.json`) the baseline was the first sample of each task, so 3 of the 27 rows compared with themselves; the final rerun passed all 27 timed samples against separate baselines. The uncoached model runs also used more turns and total input/cache tokens through Executor because the model probed nested MCP result shapes and re-fetched data between executions. All four final model answers matched the direct source result. This small pilot does not prove production reliability or subscription dollar savings.

One earlier exploratory benchmark execution failed before a useful error receipt was captured. The subsequent complete set passed. The model pilot separately captured and recovered from an interpreter error caused by guessing a result shape. Preserve those limitations when reporting the results.

## Network and data boundaries

Executor publishes only `127.0.0.1:4400`; the relay publishes only `127.0.0.1:14465`. No public tunnel is installed. Docker host access is deliberately enabled for the authored local MCP apps, so review that instance-wide setting before adding other apps. The default bundled management app remains available to the dashboard owner, but is excluded from the pilot's scoped connection.

The relay has fixed upstream URLs, refuses redirects and browser Origins other than the dashboard, rejects unknown tools before dispatch, and validates search inputs. Audit logs contain method/tool names, timestamps, status and size, never query text, response bodies, or credentials. Anonymous Executor analytics are disabled. Executor's local trace collector and data volume persist locally. Executor encrypts stored credential fields; the Docker volume itself is not encrypted beyond host-disk encryption, and it also holds the generated encryption keys.

Permitted exports for this user-authorized pilot: local source data to the local Executor runtime; the same two read results to the existing Claude subscription for the direct/gateway model comparison; public package downloads needed by the official product. No new paid provider, external publish, messages, or client record mutations are authorized.

## Stop or remove later

```bash
docker compose -f /Users/zero-suminc./projects/services/executor-pilot/compose.yaml stop
launchctl bootout gui/$(id -u)/com.zs.executor-pilot-relay
```

Those commands retain the Docker data volume and Vault entries. Back up the entire Docker volume, including the generated encryption/session keys, before upgrades or deletion. Never run `down -v` as routine cleanup. No remote Git repository or deployment is configured.

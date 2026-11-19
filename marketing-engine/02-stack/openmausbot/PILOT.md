# OpenMausBot sandbox pilot (ZAB-68, P12, rubric K1)

A sealed trial of OpenMausBot as a possible approval front-end. The engine never depends on it. If any
check below fails, close the pilot (`pilot.py stop`) and keep the receipt that names the failure.

Source: `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, Apache-2.0, version 0.1.161, pinned
HEAD `64b245bd83fa27c051e01447589388746ef86020` (tree clean). Run from source, never the desktop app.

## Commands

    02-stack/openmausbot/pilot.py config|start|stop|apply|check [--strict]|status
    08-audit/acceptance-01/openmausbot/capture_pilot.py a|b|c|d|e|all     # writes receipts/; `all` needs a strict check, and closes the pilot (receipt g) if any receipt fails
    08-audit/acceptance-01/openmausbot/capture-pinned.sh                  # receipt f
    python3 -m unittest discover -s 02-stack/openmausbot/tests            # 61 tests, no network, no model

State lives in `~/.local/state/zs-agent-business/openmausbot-pilot/` (data dir, logs, `sink.jsonl`,
`claude-audit.jsonl`, `phone-pairing.txt` mode 600). Server: `127.0.0.1:18899`. Phone route:
`https://devins-macbook-pro.tail908c18.ts.net:18900` (`tailscale serve`, tailnet only, never Funnel).

## What is set, and where it is enforced

| Requirement | Setting | Proof |
|---|---|---|
| Approval Ask | `approval: ask` per bot in `team.yaml` | `pilot.py check`, bots API |
| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
| Analytics off | NAMED GAP. PostHog is client-side in the web UI and its opt-out is browser localStorage (`omb-analytics-opt-out`); the server has no switch and the pin cannot be edited. The pilot opens no page, so nothing is sent from this Mac; `check` prints the gap on every run and fails if `serve.log` mentions it | docs/analytics.md at the pin; `pilot.py check` |
| No Composio, tunnel, relay, Cloud, Boat | flags absent from the serve command; `vps.configured=false` | check |
| Engines | `instances` in `data/config.json`: every engine id listed, only `claude` enabled (codex allowed but off: it has no cap hook here; Antigravity and Cursor off) | check |
| Computer control off | `computer: off`, `browser: false`, feature `browser=false` | check |
| Token cap | `claude_capped.py`, the Claude engine's CLI: `ZS_PILOT_TOKEN_CAP` (60000 per process) and `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (4000 per reply). Print turns: `stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (`ZS_PILOT_ONESHOT_SECONDS`, 120) and are metered from the result usage; any other format is refused | receipt e, unit tests |
| No billing key in child | server env is an allowlist (`clean_env`); wrapper scrubs `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`; every child start is audited by variable name. The wrapper refuses a print turn (exit 3, audit row `refused`) when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key (the product writes the account's auth env and apiKeyHelper there), and when settings cannot be read | receipt d, unit tests |
| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
| Approval card limit | the card shows `JSON.stringify(input)` cut to 200 characters but Allow runs the full input. The inert sink refuses a send whose compact JSON is over 180 characters or has an undeclared field, so nothing past the visible text can be Allowed unseen (a mitigation in our tool; the pin is not edited) | receipt c, unit tests |
| Two bots | Content Chief; QA (read-only: sink send tools denied by `tools.deny`) | check |
| Private phone route | tailnet-only serve on its own port; an unpaired tailnet request gets 403 | receipt b |
| Auto-update | none in a source install; the engine updater only touches engine copies the app installed under `data/engines`, which does not exist here; the server only reports a newer version | check, receipt f |

## Findings to know

1. OpenMausBot 0.1.161 has no native token cap. Its only budget needs an enterprise entitlement. The cap is
   external (the wrapper). The meter counts content length when stream-json usage is a placeholder: the first
   build counted 8000 real tokens as 19 and never fired; the real test caught it. The meter now reads the
   engine's `stream_event` lines (`--include-partial-messages`), so the cap can fire mid-message.
   The cap is per Claude process (one long-lived process per bot), not per thread.
2. The claude CLI talks to api.anthropic.com directly with the Max subscription login (OAuth). There is no
   API key anywhere, but the literal wording "no api.anthropic.com traffic" is not met (receipt d names it).
   Routing the child through the loopback proxy `:11455` would meet it; the pilot does not do that.
3. OpenMausBot's own `--tailscale` needs port 443, which another tailnet service on this Mac holds. The pilot
   uses `tailscale serve --https=18900` instead.
4. The claude child needs `USER`, `LOGNAME`, `TMPDIR`, `SHELL` in an otherwise clean environment to reach the
   login keychain; without them it reports "Not logged in".
5. Analytics (named GAP, not enforceable at this pin): PostHog is client-side in the web UI and the opt-out lives in
   the browser's localStorage, so the server cannot turn it off and the pin is not edited. The pilot opens no page, so
   nothing is sent from this Mac. A person who opens the UI must first set the opt-out in Settings. `check` prints the
   gap on every run; it is a residual risk, not a pass.
6. The Content Chief is a model: with effort low it sometimes answered "I need your go-ahead" in text instead of
   calling the send tool (no card, no send). The soul now says to call the tool at once and effort is medium; a
   text-only reply is a safe failure (nothing sent), not a gate bypass.
7. State files are owner-only (umask 077). `pilot.py start|stop|apply` take an exclusive lock.
8. Separate from the pilot: a Funnel on `:10000` proxies to `127.0.0.1:11455` (the Claude proxy). It was there
   before this work and is outside P12.

9. `pilot.py check --strict` is the full effective-configuration check (29 checks): wrapper path, instance variables,
   one MCP server only, QA send tools denied, clean pinned tree, wrapper execution evidence in the audit log. Evidence
   not yet present is PENDING; strict makes it FAIL. `apply` takes the lock, verifies it owns the port, runs a strict
   check, and opens the phone route only if that passes.

## K1 outcome

Receipt d fails the literal condition "no api.anthropic.com traffic": the claude CLI uses the subscription OAuth login
and talks to api.anthropic.com directly (no API key). Per K1 a failed check closes the pilot and names the failure.
`capture_pilot.py all` does this: it runs `pilot.py stop`, then reads back status, the tailnet route and the port, and
writes `receipts/g-pilot-closed.txt`. To trial again, run `pilot.py apply` (the HG4 environment part passes; the traffic
part needs a decision to route the child through `:11455`).

## Pending for a person (receipt b)

The approval card is proven over the private route with a paired test device (created, used, revoked). The
physical phone is offline and pairing needs the person:

1. Join the phone to tailnet `tail908c18.ts.net`.
2. Open `~/.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt` (one-time code and QR, 24 h,
   single use) and scan the QR with the MausBot phone app, or open its Link line in the phone browser.
   If it has expired: `pilot.py` then `openmausbot pair --phone ios --ttl 24h --public-url <route>`.
3. Ask Content Chief to send a test message. The card "This sends something on your behalf, so it asks you
   first" appears on the phone. Allow writes one `delivered:false` row to `sink.jsonl`; nothing leaves the Mac.

## Close the pilot

    02-stack/openmausbot/pilot.py stop     # server, claude children, tailscale serve --https=18900 off

Nothing else is installed: no launchd job, no login item, no global npm package.

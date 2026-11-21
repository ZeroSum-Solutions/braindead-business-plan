# MausBot team: tool grants per bot

Set on 2026-11-19 (audit action 7) through the local MausBot API (`PATCH /api/bots/<id>`). `team apply` only
PATCHes the fields in `zs-marketing-team.yaml`, so the `outbound` and `connectorTools` values below stay.
**Exception:** the YAML sets `computer: local` for every bot. A later `team apply` turns screen control back on
for the eight bots below, and their routine runs then fail (see "Screen control").

## What every team bot has

| Setting | Value | Why |
|---|---|---|
| `approvalMode` | `full` | The bots run engine shell commands in their working folder without a card for each one. |
| `cwd` | `.../zab68-marketing-engine/marketing-engine` | Every job runs `bin/engine` from here. |
| `outbound` | `{"policy": "ask"}` | Every connected-app call that sends, posts, invites or pays waits for Devin's tap, also at Full access. |
| `connectorTools` | `{}` | No connected-app tool at all (Gmail, Calendar, Slack app, …) until Devin grants one below. |

Internal Slack is not a connected app. It goes through `~/bin/zs-slack`, which can post only to #agent-alerts,
#agent-prs, #agent-bugs and #agent-inbox. Routines post through `slack-bridge/bridge.py`, which allows only
`alerts` and `inbox`.

## Screen control

`computer` is screen control of this Mac. It is not the shell. The MausBot server on :8799 runs as
`server/dev-server.ts` and was not started by the desktop app, so it has no screen grant. A bot with
`computer: local` fails its first turn with "Only the OpenMausBot app on this computer can let a bot use it".
That is what happened to the first Day-end run (`9173d863`).

| Bot | `computer` | Reason |
|---|---|---|
| Marketing Chief, Intel Scout, Story Miner, Scriptwriter, Writer, QC Judge, Gatekeeper, Analyst | `off` | They need only the shell and the engine. |
| Video Editor, Motion Designer | `local` (unchanged) | They may need an editing app on screen. Their turns fail until the desktop app starts the server. |

To keep this setting, change `defaults.computer` (or set it per bot) in `zs-marketing-team.yaml` before the next `team apply`.

## Reads that need no new grant (checked 2026-11-19)

| Read | How | Who uses it | Check |
|---|---|---|---|
| Asset folder | `assets/raw/<day>/`, `assets/INDEX.json` (shell) | Video Editor, Story Miner, Chief | `ls assets/raw` → `2026-11-17 2026-11-19 day-01`; INDEX.json readable |
| Phone edits (stay on this Mac) | `~/Inbox/misc/zs-agent-business/2026-11/2026-11-19-phone-edits/` | Video Editor, QC Judge | listed: `A-take-5.mp4`, `B-56-days-left-v2.mp4`, … |
| ZAB tracker | `~/bin/zs-plane show ZAB-68` (read) | Chief, Analyst | rc 0 |
| Internal Slack | `bin/engine ops readback` (alerts), `slack-bridge/bridge.py readback`, `03-pipelines/gate/slack_read.py` (replies) | Chief, Gatekeeper | `7 of 7 sent alert receipts found in Slack #alerts`; bridge posts verified |
| Local transcripts | `00-research/video-transcripts/*.txt` | Story Miner, Scriptwriter, Intel Scout | 4 files |
| MausBot runs | `GET http://127.0.0.1:8799/api/routines` | metric due-check, bridge | used by both scripts |

## Grants that need Devin (not done: each is a new OAuth connection)

The Composio key cannot open a session now. `GET /api/connectors/connected` returns: *"This API key does not have
the permissions required for POST /api/v3.1/tool_router/session ... requires "session_management" write access"*.

1. **Composio key:** in the Composio dashboard, give the API key that MausBot uses write access to
   `session_management`, or make a new key with it and save it in MausBot's connected-apps settings.
2. **Gmail** (newsletters and competitor mail): in MausBot → Connected apps, connect Gmail for
   devszerosum@gmail.com. Then grant **only Intel Scout** these read tools:
   `GMAIL_FETCH_EMAILS`, `GMAIL_FETCH_MESSAGE_BY_MESSAGE_ID`, `GMAIL_FETCH_MESSAGE_BY_THREAD_ID`.
3. **Google Calendar** (shoot days, launch dates): connect Google Calendar for devszerosum@gmail.com. Then grant
   **only Marketing Chief** these tools: `GOOGLECALENDAR_EVENTS_LIST`, `GOOGLECALENDAR_LIST_CALENDARS`.
   `GOOGLECALENDAR_CREATE_EVENT` stays off. If it is added later, `outbound: ask` still puts it behind a card when the event invites someone.

After the connections exist, the per-bot grants are a plain API call (no new OAuth):

```sh
curl -s -X PATCH http://127.0.0.1:8799/api/bots/bb457d8c-1dd5-48bb-b579-2ed48dac75c0 -H 'Content-Type: application/json' \
  -d '{"connectorTools":{"gmail":{"tools":["GMAIL_FETCH_EMAILS","GMAIL_FETCH_MESSAGE_BY_MESSAGE_ID","GMAIL_FETCH_MESSAGE_BY_THREAD_ID"]}}}'
curl -s -X PATCH http://127.0.0.1:8799/api/bots/17131a3d-28a2-4f80-b308-99707a3f2b4f -H 'Content-Type: application/json' \
  -d '{"connectorTools":{"googlecalendar":{"tools":["GOOGLECALENDAR_EVENTS_LIST","GOOGLECALENDAR_LIST_CALENDARS"]}}}'
```

Never grant a send tool: `GMAIL_SEND_EMAIL`, `GMAIL_REPLY_TO_THREAD`, `GMAIL_SEND_DRAFT`, `GMAIL_CREATE_EMAIL_DRAFT`
(drafts are not needed), or any Slack app tool. All public posting stays manual (Devin, in the app).

## Bot IDs

| Bot | ID |
|---|---|
| Marketing Chief | 17131a3d-28a2-4f80-b308-99707a3f2b4f |
| Intel Scout | bb457d8c-1dd5-48bb-b579-2ed48dac75c0 |
| Story Miner | 8e2f60de-c777-4bc6-9963-dd651897900c |
| Scriptwriter | 5aefe1d7-8688-460a-8106-67d83dd17648 |
| Video Editor | 848d9587-cb0a-419a-87a8-ce6c9ccdfdfc |
| Motion Designer | f5b83e26-c1b4-47ea-81e0-4218bd44a00d |
| Writer | 873bdee4-425b-40b3-85d1-217ed57ff98e |
| QC Judge | ed108a08-3942-4348-bf5c-00c61dabb496 |
| Gatekeeper | 9d33b888-17d0-4714-9533-a1cbc1a7145b |
| Analyst | 473aecf7-ba69-40b3-bb05-35bc98dd05d6 |

Check the live values with:
`curl -s http://127.0.0.1:8799/api/bots | python3 -c "import json,sys;[print(b['name'],b.get('outbound'),b.get('connectorTools'),b.get('computer')) for b in json.load(sys.stdin)['bots']]"`

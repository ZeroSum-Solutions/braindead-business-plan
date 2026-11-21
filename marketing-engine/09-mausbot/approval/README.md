# MausBot approval cards

The second human approval path of the gate (`03-pipelines/gate`), next to Slack thread replies.
The carrier is `mausbot_card`. The code is in `03-pipelines/gate/mausbot.py`. The tests are in
`08-audit/gate-tests/b6/`.

Status: **closed**. `devices.json` has `enabled: false` because no device is paired with MausBot yet.
The Slack thread path still works unchanged.

## Flow
1. `engine gate register <request.json> --action handoff --post-card --carrier mausbot`
   - registers the envelope and its digest;
   - takes the bind time;
   - sends the Gatekeeper bot (`gatekeeper_bot_id`) a new thread that asks it to raise one
     `ask_user` question card with the exact text and the options `approve <short>` / `reject <short>`;
   - records the thread as the request's card (`card.posted`, carrier `mausbot_card`).
2. Devin taps `approve <short>` on the card in the MausBot app on his paired phone.
3. `engine gate ingest --carrier mausbot` reads the thread and the session list (GET only), and records
   the decision through `ledger.record_decision`, the same function the Slack path uses.
4. When an action consumes the approval, `core.authorize` re-reads the card and the sessions. A
   withdrawn, changed or contradicted card fails.
5. To withdraw an unused approval, run `engine gate revoke-card <short>` and tap `revoke <short>`.

## What the card binds
The card question must contain this line exactly:

```
ZS-GATE-BIND v1 digest=<64 hex> gate=<gate> dest=<destination> expires=<window.not_after> media=<role:sha12,...> caption_sha256=<12 hex>
```

The options must be exactly `approve <short>` and `reject <short>`; a revoke card has `revoke <short>`
and `keep`. The digest covers every byte of the envelope. A changed media byte, caption, destination
or window gives a new digest. The old card then does not show the new binding line, and the old
approval is voided when the target is registered again.

## What counts
A decision counts only when all of these are true:
- `answeredBy.kind` is `session`. The MausBot server writes this field from the request's auth, and
  a request body cannot set it.
- No `via`: a call or a reaction does not count.
- The session is enrolled in `devices.json` by `session_id` and `person_key`, and the person is in
  `05-brand/people.json` and may decide that gate.
- The server still lists the session, so it is not revoked or unpaired.
- The session is not an access token.
- The person key derived from the session equals the key on the answer.
- The card is not dismissed, expired or stopped.
- The card was raised after the bind time, in the bound thread.

These are refused:

| Answer | Why it is refused |
|---|---|
| `loopback` | On this dev server every local process is the loopback owner: the desktop app, the CLI, and any Full-access bot's shell. |
| `worker` | The Slack worker or another service answered. |
| `bot` | A Chief of Staff answered for a person. |
| No answerer | The card is unanswered, or the bot answered it itself. |
| A typed line in the thread | `approve <short>`, "Devin approved" or anything else typed is never a decision. |

## Enrolling a device (Devin)
1. Pair the phone with MausBot (QR or pairing code, from the desktop app's pairing screen).
2. Run `engine gate mausbot-sessions` and pick the phone's row. It prints the session id, label and
   person key, and never a token.
3. Add the device to `devices.json`, set `"enabled": true` and commit. Use this shape:
   `{"person": "devin", "session_id": "...", "person_key": "p_...", "label": "Devin iPhone"}`.
   At consume time the gate refuses a `devices.json` that differs from git HEAD.

## Residual risk
- **Local files.** The MausBot store (`~/.openmausbot/messages.db`, the session file) and this
  checkout belong to the same macOS user as the bots. A Full-access bot that writes those files
  directly could forge a card answer or a session row. The API cannot do this, but the files can.
  The committed `devices.json` check stops a working-copy enrollment, and the audit hash chain
  covers the gate's own rows. Nothing local is tamper-proof against a same-user process. The Slack
  path is stronger because Slack keeps the record on its own servers.
- **No owner token.** The dev server has no desktop mutation token, so desktop taps are `loopback`
  and are refused. Approve from the paired phone.
- **Unsigned answers.** MausBot does not sign card answers. A signed answer (a device key signing
  `digest + answer`) would remove the local-file risk. That needs a change in OpenMausBot itself.

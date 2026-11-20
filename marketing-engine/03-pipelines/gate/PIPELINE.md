# gate

The approval gate. Nothing reaches a real person or a public surface without a person's decision on
the exact bytes. The engine has no way to publish: there is no post command and no approve-write
command (`engine gate scan` proves it). A person posts by hand from the handoff folder.

## Commands

    bin/engine gate register <request.json> --action handoff|send [--base DIR] [--post-card [--carrier slack|mausbot]] [--rehearsal]
    bin/engine gate spend-register --vendor V --unit usd|credits --amount N --purpose P [--package P01] [--post-card]
    bin/engine gate ingest [--digest HEX] [--carrier slack|mausbot]   # read Slack replies (or MausBot card taps)
    bin/engine gate revoke-card <digest>           # MausBot: ask the Gatekeeper for a revoke card in the bound thread
    bin/engine gate mausbot-sessions               # MausBot: list paired sessions (no tokens) to enroll a device
    bin/engine gate status <digest>
    bin/engine gate spend --vendor V --unit U --amount N --purpose P [--package P] [--cost-probe X] [--execute]
    bin/engine gate scan                           # HG1: no publish scope, call, post or approve-write command
    bin/engine gate carrier [--post] [--read]      # carrier test, writes 08-audit/gate-tests/carrier.json
    bin/engine handoff <request.json> [--execute]  # the post gate: stage bytes, authorize, write the outbox
    bin/engine send <request.json> [--execute]     # the send gate: same, for mail (inert sink)
    bin/engine audit verify [--rehearsal]          # hash chain plus gate cross-checks; names the broken row

Dry run is the default for handoff, send and spend. `--execute` consumes the approval and writes one receipt.

## Request JSON (handoff and send)

    {"gate": "post"|"send", "target_ref": "day01-pack", "surface": "reel", "account": "@handle",
     "audience": "public", "destination": "instagram:@handle", "payload": {"caption": "...", "crop": "9:16",
     "ai_label": "...", "music_label": "...", "url": "..."},
     "files": [{"role": "video", "path": "final.mp4"}, {"role": "cover", "path": "cover.png"}],
     "recipients": ["ref:list-1"], "window": {"not_before": "2027-01-14T14:00:00Z", "not_after": "2027-01-14T23:00:00Z"}}

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 bind | `engine gate register` | request JSON, files on disk | envelope, 64-hex digest, `request.registered` audit row, review card text | gate | none (read and record) |
| 2 ask | `engine gate register --post-card` | digest | card in #agent-inbox, `card.posted` audit row | gate | none (internal channel) |
| 3 decide | a person replies `approve <12 hex>` in the card thread | Slack reply by an ID in `05-brand/people.json` | none yet | Devin, Alex or Meagan by gate | the approval itself |
| 4 record | `engine gate ingest` | Slack thread replies | `approvals` row plus `approval.recorded` audit row | gate | none (refuses bots, edits, strangers) |
| 5 authorize | `engine handoff` or `engine send` (dry run) | request JSON | decision with every refusal reason | gate | none |
| 6 hand off | `engine handoff --execute` | request JSON, live Slack re-check | consumed approval, outbox folder, `handoff.receipt` audit row | gate | the approval from step 3 |
| 7 audit | `engine audit verify` | `data/audit.jsonl`, `data/approvals.jsonl` | pass, or the first broken row | gate | none |

## Rules (SPEC 4.2)

- The digest is SHA-256 of canonical JSON over action, gate, target, surface, account, audience, destination,
  payload, file hashes, recipients and window. Any change gives a new digest and needs a new approval.
- Only a Slack thread reply by an allowlisted human counts, or a tap on a MausBot card bound to the digest from a
  paired session enrolled in `09-mausbot/approval/devices.json` (committed). A bot, an app, an edited message, a
  journal file, a typed name, a screenshot, a loopback/worker/bot card answer or a typed MausBot line never does.
  The Plane-comment carrier is closed (see `carrier.json`). The MausBot carrier is closed until a device is
  enrolled; trust model and residual risks: `09-mausbot/approval/README.md`.
- An approval expires (72 h), is used once, can be revoked until used, and is checked against its destination.
- A cap is hard: only a person editing `02-stack/budget.json` raises it.

## Done check

`pytest 08-audit/gate-tests` passes, `bin/engine gate scan` exits 0, `bin/engine audit verify` exits 0.

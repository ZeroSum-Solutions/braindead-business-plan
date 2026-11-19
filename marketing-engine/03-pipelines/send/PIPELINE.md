# send

`engine send` releases an approved mail pack to a local outbox sink. Nothing is sent: the sink is inert and counts its writes. The work is done by `03-pipelines/gate/`; this folder only gives the command its name.
Read `03-pipelines/gate/PIPELINE.md` for the request format and the whole approval path.

## Command

    bin/engine send <request.json> [--base DIR] [--execute] [--rehearsal]

Dry run is the default. `--execute` needs one live approval for the exact bytes, re-checked on Slack.

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 stage | `gate/actions.py` | request JSON, files | private copy of the bytes | gate | none |
| 2 authorize | `gate/core.py authorize` | envelope, ledger, `05-brand/people.json` | decision, every refusal reason | gate | the send approval (Slack reply by an allowlisted person) |
| 3 write | `gate/sinks.py` | staged bytes, receipt in the ledger | outbox folder under `data/_sinks/`, one counter line | gate | consumed in step 2 |
| 4 receipt | `gate/ledger.py audit` | decision | `send.receipt` audit row | gate | none |

## Done check

Dry run prints `"allowed": false` with reasons when no approval exists; with a live approval, `--execute`
prints one receipt and a second `--execute` is refused.

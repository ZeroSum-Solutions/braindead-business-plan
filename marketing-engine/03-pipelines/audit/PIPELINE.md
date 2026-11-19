# audit

`engine audit verify` checks the audit hash chain of `data/audit.jsonl` and the gate's cross-checks:
every approval row traces to an `approval.recorded` audit row, every status change to an audit row, and every
receipt to a consumed approval. On a planted edit it exits 1 and names the row.

## Command

    bin/engine audit verify [--rehearsal | --both]

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 chain | `_lib/data.py verify_audit_chain` | `data/audit.jsonl` raw bytes | pass, or `row N (id): reason` | engine | none |
| 2 cross-check | `gate/ledger.py cross_check` | `data/approvals.jsonl`, audit rows | list of rows that were written outside the gate | gate | none |
| 3 report | `engine audit verify` | steps 1 and 2 | JSON report, head hash, exit code | gate | none |

## Limit

Deleting the newest rows leaves a valid chain. Keep a copy of the head hash somewhere the engine cannot write
(a Slack post by the daily job is enough) and compare it.

## Done check

`bin/engine audit verify` prints `"ok": true`; after a planted edit it exits 1 and names the row.

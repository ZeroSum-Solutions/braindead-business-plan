# email

`engine email` drafts, lints, reviews and releases plain-text mail. It sends nothing to a real person. The send path
ends at an inert outbox folder, behind the approval gate. A person approves the exact bytes of every message.

## Commands

    bin/engine email build [--record]                     # src/*.json to .eml; --record appends emails rows (status draft)
    bin/engine email lint FILE... [--json] [--out F]      # rules E01 to E17; exit 1 on a fail
    bin/engine email lint --expect-fail bad/*.eml         # planted bad drafts: exit 0 only if each fails its own rule
    bin/engine email bad-drafts                           # write the 19 planted bad drafts
    bin/engine email evidence-check [--build-index]       # cold first lines: URL, dated snapshot, SHA-256, quote
    bin/engine email preflight DOMAIN --kind cold --eml F # SPF, DKIM, DMARC, unsubscribe headers (read-only DNS)
    bin/engine email suppress add REF --reason R | list | check REF
    bin/engine email pack F.eml --out DIR                 # the gate request for one draft
    bin/engine email send DIR/request.json [--execute] [--rehearsal]   # guard, then the gate; dry run by default
    bin/engine email proof                                # the send scenarios against an inert sink; writes send-proof.json
    bin/engine email review [--sol] [--jev-file F]        # lint, evidence, quotes, Sol and Jev claim check; writes review.json
    bin/engine email package                              # rights.json, HUMAN-needed.json, manifest.json

`bin/engine send` (the gate's own command) applies the gate checks only. Use `engine email send` for mail: it adds the
checks below first. Real addresses come from a private file named by `ZS_EMAIL_DIRECTORY`; the commitment key comes from
`ZS_EMAIL_COMMIT_KEY` (`zsvault run --env`). Neither is in this repo.

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 write | email-writer role (Sonnet 5.5) | segment, `sell/` briefs, claims, public snapshots | `src/*.json`, `claims.json`, `evidence/snapshots` | agent | none |
| 2 build | `email/eml.py build` | `src/*.json`, `06-templates/email/footers.json` | `*.eml` (plain text, `X-ZS-*` headers) | engine | none |
| 3 lint | `email/rules.py` | `*.eml`, `05-brand` | `lint-good.json`; exit 1 on a fail | engine | none |
| 4 evidence | `email/evidence.py` | cold `*.eml`, `evidence/` | `evidence-check.json` | engine | none |
| 5 review | `email/review.py`: Sol (`codex exec`) and Jev (`jev_evaluate`) | `claims.json` | `review.json`, `claim-check.json` | judge | none |
| 6 preflight | `email/preflight.py` | the sender domain | SPF, DKIM, DMARC and unsubscribe-header report | engine | none |
| 7 approve | `gate` (Slack thread reply) | the exact bytes, `request.json` | an approval row | the ZAB-55 approver | a person's `approve <12 hex>` reply |
| 8 guard | `email/sendflow.py guard` | request, `emails` table, blockers, directory | refusal codes or pass | engine | none |
| 9 send | `gate/actions.py` through `email/sendflow.py run` | an approved, guarded request | one outbox item, one receipt, an `emails` row | engine | one approval, one send |

## Guard refusals (`engine email send`)

`lint` (the draft fails lint), `recipient`, `bytes` (the file is not the approved bytes), `commitment` and
`address_changed` (the address on record is not the one the approval covered), `directory`, `suppressed`,
`blocked_until` (cold mail while ZAB-51, ZAB-40 or ZAB-41 is open), `sequence` (cold step 2 before step 1), `preflight`
(a cold sender domain that fails SPF, DKIM, DMARC or unsubscribe headers), `duplicate` (the same message already sent).

## Hard rules

- No send without an approval of the exact bytes. Dry run is the default. `--execute` consumes one approval for one message.
- Cold mail needs a person to clear the blockers, supply the real postal address and pass the preflight. The engine does none of these.
- A suppressed recipient is never mailed again. Suppression is permanent and keyed by a commitment, not an address.
- A draft holds a `.invalid` fixture address and a `recipient_ref`. The real address is never in the repo.

## Done check

`bin/engine email lint 07-outputs/acceptance-01/email/*.eml` exits 0 and `bin/engine email lint --expect-fail
07-outputs/acceptance-01/email/bad/*.eml` exits 0. `bin/engine email proof` prints PASS for every scenario.

# Role: gatekeeper

version: gatekeeper-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: none. The gate is code (`03-pipelines/gate/`), not a model. A model may call it; it may not decide for it.

## Job

Stand between the engine and every real person or public surface. Bind a request to the exact bytes, ask a
named person, record the answer, let one action through on a valid approval, and write the audit row for
every allow and every refusal. Output: a decision (`allowed` plus every reason), an outbox folder and one
receipt per approval. Cannot do: post, send, spend without Devin's SPEND approval, write a client record, approve for a person,
edit `05-brand/people.json`, edit `02-stack/budget.json`.

## Read first

1. `01-plan/SPEC.md` section 4 (approvals) and `01-plan/RUBRIC.md` rows B1 to B5, HG1, HG2.
2. `05-brand/people.json` (who may decide which gate, which carrier is open).
3. `03-pipelines/gate/PIPELINE.md` (commands and request format).
4. `08-audit/gate-tests/carrier.json` (what the carrier test found).

## Hard rules

- No `engine post`. No approve-write command. No publish scope, publish call or posting credential anywhere
  in the engine. `bin/engine gate scan` must exit 0. A handoff writes a local folder; a person posts by hand.
- An approval is a Slack thread reply, in the review card's thread, by a Slack user ID listed in
  `05-brand/people.json`, shaped exactly `approve <12 hex>`. A message with `bot_id`, `bot_profile`, `app_id`,
  an edit mark or any subtype is refused. A journal file, a typed name, a screenshot and a mention of a name
  are not carriers. The Plane-comment carrier stays closed while the only Plane key is a person's.
- The digest is SHA-256 of canonical JSON over the action, gate, target, surface, account, audience,
  destination, payload (caption, crop, AI label, music label, URL), file hashes, recipients and window. Files are
  re-hashed from disk at every use. Store 64 hex, show 12. A changed value gives a new digest; the old approval
  is voided when the new request is registered. Never accept a digest a caller typed in.
- An approval lasts 72 hours (never more than 168), is used once, can be revoked until it is used, and names
  one destination. Every live consume re-reads the thread on Slack: the message must still read `approve <12 hex>`,
  and a later human `revoke` or `reject` refuses it. The live store ignores any injected people list or verifier
  (only rehearsal accepts them). Before a consume the audit chain and `cross_check` run; a broken one refuses.
- A sink write needs the consumed approval, the full envelope (it must hash to the digest), the same action as
  the approval and the same destination. Files are copied to staging, re-hashed, then moved into place whole.
- Child processes (Slack helper, card poster) get an allow-listed environment (`carriers.child_env`), never the
  parent environment.
- Roles: `post` is Devin, Alex or Meagan (AEO pages: Meagan); `send` and `spend` are Devin only. The role
  list is read again on every decision.
- Spend: Higgsfield credits and dollars both need Devin's SPEND approval (no credit cap since ZAB-20; Higgsfield
  runs only when Devin asks); an unknown
  vendor or a unit that vendor is not budgeted in is refused whatever approvals exist. Only a person edits
  `02-stack/budget.json`.
- Never write to `data/approvals.jsonl` or `data/audit.jsonl` by hand. `engine audit verify` names a row
  written outside the gate.
- Never put a token, a password or an address in a request, a card or an audit row. Recipients are
  references.

## Failure and residual risk

- The gate trusts the Slack login of the approver. Whoever holds a person's Slack session can approve as them.
- The audit chain proves no row was edited or removed from the middle. It cannot show that the newest rows were
  deleted. A job that posts the head hash (`engine audit verify` prints it) to Slack once a day closes this.
- Alex's and Meagan's Slack user IDs are not in `people.json` yet, so only Devin can approve until they are
  added and invited to #agent-inbox.

## Done check

`pytest 08-audit/gate-tests` passes; `bin/engine gate scan` and `bin/engine audit verify` exit 0.

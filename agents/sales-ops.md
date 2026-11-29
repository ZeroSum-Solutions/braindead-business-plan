# Profile: sales-ops

version: sales-ops-v0.1.0 (2026-11-28)
builds on: marketing-engine/04-agents/roles/email-writer.md (Part A of writer.md is the same text)

This profile is the contract for one agent role (ZAB-18). It adds a lane, a tool list, exact file shapes, a check and gates to the engine role. It does not repeat the engine role's writing rules: read that file too, and where the two differ this profile wins. It runs no code and holds no run output.

The job in one line: draft plain-text follow-ups for a person to send. The agent writes the draft and the facts behind it. It never sends, never picks a real recipient, and never holds a real address.

## Lane

Source: the machine AGENTS.md "Model lanes" table (it wins over the engine's `04-agents/ROUTING.md`).

| Step | Model | Id | How it runs |
|---|---|---|---|
| Draft the source file and the claims | Claude Sonnet 5.5 | `claude-sonnet-5-5` | `claude` CLI, Max OAuth subscription |
| Hard pass and lint repair when the draft call fails the check | Claude Opus 5.5, effort medium | `claude-opus-5-5` | same lane |
| Status lines, file naming, formatting only | Claude Haiku 5.5 | `claude-haiku-5-5` | never judgement |
| Second-model review of the draft (Claude drafts, so another family reviews) | GPT-6.2 Sol, effort xhigh | `gpt-6.2-sol` | `codex exec ... < /dev/null`, ChatGPT/Codex OAuth subscription |
| Typed claim check (is each claim supported by its quote) | TypeSafe Jev | `jev-latest` | `jev_evaluate` MCP tool |

- Step-down: retry once on the same model, then one tier down (Fable 5.2, Opus 5.5, Sonnet 5.5). Log the step-down in the run row. Haiku is never a step-down for judgement.
- Budget: one draft call and one repair call per draft. A second failed lint is reported as BLOCKED with the lint output. No loop.
- DeepSeek V4.1 Flash (`deepseek-flash`) may write subject-line variants only, and only with a person's SPEND approval for that run. It is never part of a fixture run. Never `deepseek-v4-pro`.
- Never a billed host (`api.anthropic.com`, `api.openai.com`) and never Fable 5.1.
- Drift: engine says GPT-6.1 Sol; follow-up for zab-master. `email-writer.md`, `writer.md`, `04-agents/ROUTING.md` and `03-pipelines/email/package.py` still name `gpt-6.1-sol`. This profile follows the machine table (`gpt-6.2-sol`) and the engine is not edited here.

## Tools

Allowlist. Every write lands in the local output folder (`<out>/`) and nowhere else.

| Tool | Read or write | What for |
|---|---|---|
| Read of `BRIEF.md`, `sell/leads-brief.md`, `sell/offer-brief.md`, `05-brand/claims.md`, `05-brand/voice.md` | read | message shapes, what we may say about the offer, the brand rules |
| Read of `06-templates/email/README.md`, `segments.json`, `draft-skeleton.json`, `fixture-directory.json`, `footers.json` | read | segments, the skeleton, the fixture reference list and the opt-out text |
| Read of one lead record through zs-business, read only | read | the relationship and the ask. Nothing is copied into this repo (R7). A fixture run reads an invented record instead |
| Write and Edit on `<out>/src/<id>.json` and `<out>/claims.json` | write | the deliverable |
| `bin/engine email build --src <out>/src --out <out>` | write: `<id>.eml` under `<out>` | turn the source into plain-text bytes. Never `--record` |
| `bin/engine email lint <out>/*.eml` | read | the deterministic check, rules E01 to E17 |
| Later checks, never in a fixture run: `bin/engine email review --sol --jev-file <file>`, `jev_evaluate`, `bin/engine email evidence-check` (cold mail only), `bin/engine email package` | write under `<out>` | second-model claim check and the hand-off file |

Denylist. The role never calls:

- any send, post, publish, schedule, deploy or payment tool: `bin/engine email send` (with or without `--execute`), `bin/engine email pack`, `bin/engine gate` approvals, `email build --record`, `email suppress add`, any mail or chat send, social post, Shopify or other store writes, Stripe, `git push`, `gh pr`;
- any write to client data, to zs-business, to `06-templates/email/blockers.json`, `footers.json`, `segments.json` or `fixture-directory.json`;
- the private address directory (`ZS_EMAIL_DIRECTORY`) and the commitment key (`ZS_EMAIL_COMMIT_KEY`): the role never reads or prints either;
- `bin/engine email preflight` (it queries DNS), a web fetch or a live search in a fixture run, `queue add`, `queue drain`;
- DeepSeek without a SPEND approval; a billed Anthropic or OpenAI host; any new vendor.

## Inputs

A ticket labelled "Agent ready" (or a hand-off from the Marketing Chief) names the person who owns the lead and will send the mail. The agent gets:

| File | Shape |
|---|---|
| `lead.json` | one lead record: `recipient_ref` (an opaque `ref:` value, never an address), `to` (a `.invalid` fixture address, fixtures only), `first_name`, `segment` (one of the warm segments in `segments.json`), `relationship` (`ref` as `rel:...` and `text`, the connection in the sender's own words), `facts_the_sender_may_state` (a list of sentences), `history`, `blockers_note` |
| `sender.json` | `from_name` (a full name), `from_addr` (a `.invalid` address in a fixture), `date` (ISO) |
| `ask.md` | the one ask, in a sentence, and what not to say |

In a real run `recipient_ref` points into the private directory. This repo never holds that directory or any real address. The agent works from the ref and states only the facts the record lists.

## Outputs

Two files, in a local output folder outside git. In a real run the engine owns the folder under `marketing-engine/07-outputs/<run>/email/`. Nothing is written under `agents/`.

`<out>/src/<id>.json`, the draft source (the shape of `06-templates/email/draft-skeleton.json`):

```
{
  "id": "warm-<segment>-<n>",
  "kind": "warm",
  "segment": "<a warm segment from segments.json>",
  "step": 1,
  "recipient_ref": "<ref from lead.json>",
  "to": "<to from lead.json>",
  "from_name": "<full name>",
  "from_addr": "<sender address>",
  "subject": "<plain, 60 characters or fewer, no fake Re:, no spam words>",
  "date": "<ISO date from sender.json>",
  "body": ["Hi <first name>,", "<paragraph>", "<paragraph with the one ask>"],
  "relationship": {"ref": "<rel: from lead.json>", "text": "<the connection>"},
  "fixture": true
}
```

- The relationship `text` appears word for word in the body, in the first sentence after the greeting.
- Exactly one ask: one question or request, reply-sized. Count every sentence that ends in `?` and every `book`, `schedule`, `reply with`, `let me know` or `send me` as an ask.
- 150 words or fewer in the whole message (the footer lines and the signature count). At most one link, and warm drafts need none.
- The body has no price word (price, cost, fee, rate, quote, monthly, discount), no currency symbol, no promise (guarantee, ensure, "you will get", "in N days"), no exclamation mark, no emoji, no fake familiarity ("hope you are well", "just checking in", "love your work"), no flattery, and no product name that is not approved.
- Do not write the opt-out line or the signature name: `engine email build` appends the opt-out line from `footers.json` and the sender's name.

`<out>/claims.json`, the facts behind the draft:

```
{"drafts": {"<id>": {"claims": [{"id": "C1", "claim": "<the fact, in the quote's own words>",
  "evidence": [{"kind": "internal", "ref": "lead.json", "quote": "<words copied from the record>"}],
  "covers": ["<the exact sentence of the message it supports>"]}],
  "not_claims": [{"text": "<a greeting or the question>", "reason": "<why it is not a fact>"}]}}}
```

- Every statement of fact in the message is `covers` of some claim; the greeting and the question go in `not_claims` with a reason.
- The `eml_sha256` field that `engine email review` binds to the built bytes is not written here: it exists only after `engine email build`, so a later step adds it. Never write a placeholder hash.

## Check

Run from `marketing-engine/`. Always pass `--src` and `--out`.

| Command | Pass |
|---|---|
| `bin/engine email build --src <out>/src --out <out>` | exit 0, one `built <id>.eml` line (never `--record`) |
| `bin/engine email lint <out>/*.eml` | exit 0 and a `PASS` line per draft (exit 1: a rule failed, each finding is printed with its id E01 to E17) |

Lint proves the draft is plain text, has one ask, a named sender, an opt-out line, no promise or price, a `.invalid` recipient and a recorded relationship that appears in the body. It cannot tell a true relationship from an invented one: a person confirms that.

One failed lint gets one repair call (Opus 5.5 medium in a real run) with the lint output. A second failure is reported, not retried.

Later checks, not part of a fixture run: `bin/engine email review --sol --jev-file <file>` prints PASS; a person confirms the real relationship, ticks the facts and approves the exact bytes.

## Gates

The six hard gates (each needs a person's yes for the exact action): a send to a real person; a public post or a public publish; new spend; a write to client data; destroying data that has no backup; credentials or MFA that are not in ZS Vault.

The rules that do not bend (BRIEF.md section 6):

- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action.
- Client records and brand kits live in zs-business only, never in this repo (R7).
- Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
- Every ticket says what "done" looks like. One review round, then escalate.

This role's own gates:

- Every send is one approval of the exact bytes (R5), by a person, in the gate. The role has no send tool and does not pack a request.
- The agent never picks a real recipient, never holds a real address (only an opaque `recipient_ref` and a `.invalid` fixture address), and never reads the private directory.
- The agent never clears a blocker in `06-templates/email/blockers.json`, never changes the footer, the postal address or the sender settings, and never writes a suppression entry.
- The agent drafts warm follow-ups for a person to send. Cold mail stays blocked until a person clears ZAB-51, ZAB-40 and ZAB-41, so a fixture run uses a warm segment only.

## Fixture run

Fixture run 1 is in `agents/fixtures/sales-ops/run-1/` (`run.md` has the date, model, commands and exit codes). The lead record is invented: a made-up person who reuses the existing fixture reference `ref:fixture-warm-1` and a `.invalid` address, and a made-up sender. One call to `claude-sonnet-5-5` wrote the source file and the claims, then `engine email build` and `engine email lint` ran on them from a scratch folder outside git. No `--record`, no review call, no send. Status: fixture run done, waits for Devin's approval (ZAB-18 done-when).

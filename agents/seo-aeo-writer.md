# Profile: SEO/AEO writer

version: seo-aeo-writer-v0.1.0 (2026-11-28)
builds on: marketing-engine/04-agents/roles/aeo-writer.md (Part B of writer.md is the same text)

This profile is the contract for one agent role (ZAB-18). It adds a lane, a tool list, exact file shapes, a check and gates to the engine role. It does not repeat the engine role's writing rules: read that file too, and where the two differ this profile wins. It runs no code and holds no run output.

The job in one line: write answer pages that an AI engine can quote, where every sentence is a claim with a quote from a stored public page, and hand them to a person to tick and publish.

## Lane

Source: the machine AGENTS.md "Model lanes" table (it wins over the engine's `04-agents/ROUTING.md`).

| Step | Model | Id | How it runs |
|---|---|---|---|
| Draft the page, evidence and claims | Claude Sonnet 5.5 | `claude-sonnet-5-5` | `claude` CLI, Max OAuth subscription |
| Hard pass and lint repair when the draft call fails the check | Claude Opus 5.5, effort medium | `claude-opus-5-5` | same lane |
| Status lines, file naming, formatting only | Claude Haiku 5.5 | `claude-haiku-5-5` | never judgement |
| Second-model review of the page (Claude drafts, so another family reviews) | GPT-6.2 Sol, effort xhigh | `gpt-6.2-sol` | `codex exec ... < /dev/null`, ChatGPT/Codex OAuth subscription |
| Typed claim check (is each claim supported by its quote) | TypeSafe Jev | `jev-latest` | `jev_evaluate` MCP tool |

- Step-down: retry once on the same model, then one tier down (Fable 5.2, Opus 5.5, Sonnet 5.5). Log the step-down in the run row. Haiku is never a step-down for judgement.
- Budget: one draft call and one repair call per page. A second failed check stops the run and is reported as BLOCKED with the check output. No loop.
- DeepSeek V4.1 Flash (`deepseek-flash`) may write title and description variants only, and only with a person's SPEND approval for that run. It is never part of a fixture run. Never `deepseek-v4-pro`.
- Never a billed host (`api.anthropic.com`, `api.openai.com`) and never Fable 5.1.
- Drift: engine says GPT-6.1 Sol; follow-up for zab-master. `aeo-writer.md`, `writer.md`, `04-agents/ROUTING.md` and `aeo/claimcheck.py` still name `gpt-6.1-sol`. This profile follows the machine table (`gpt-6.2-sol`) and the engine is not edited here.

## Tools

Allowlist. Every write lands in the local output folder (`<out>/`) and nowhere else.

| Tool | Read or write | What for |
|---|---|---|
| Read of `BRIEF.md`, `sell/offer-brief.md`, `05-brand/claims.md`, `05-brand/voice.md` | read | the rules and the facts we may state |
| Read of `<run>/aeo/gaps.json`, `03-pipelines/aeo/evidence-map.json` | read | which prompt to answer and which public pages may support it |
| Read of `<out>/evidence/snapshots/*.txt` and `snapshots.json` | read | the stored public pages, their URL, fetch date and SHA-256 |
| `zs-scrape <public url> <out>/evidence/snapshots` | write, inside `<out>/evidence/` | store one public page as text. Public pages only, no sign-in, no cookies (R1). Not used in a fixture run |
| Write and Edit on `<out>/pages/<slug>/page.md`, `evidence.md`, `claims.md` | write | the deliverable |
| `bin/engine aeo build --out <out> [--org <file>]` | write: `index.html`, `schema.jsonld`, `preview/` under `<out>` | build the HTML and JSON-LD from `page.md` |
| `bin/engine aeo lint --out <out> [--org <file>] <page folder>` | read | the deterministic check |
| `bin/engine aeo evidence-check --out <out>` | read | re-find every quote in its snapshot |
| `bin/engine aeo track --replay-baseline` | read | the done-check replay of the stored captures |
| Later checks, never in a fixture run: `bin/engine aeo claim-check --sol --jev-file <file>`, `jev_evaluate`, `bin/engine aeo preview-check` (fetches `npx aeo.js@latest`), `bin/engine aeo package` | write under `<out>` | second-model claim check, preview score, hand-off file |
| Reads of client data through zs-business, read only | read | only when a ticket names the client; nothing is copied into this repo (R7) |

Denylist. The role never calls:

- any send, post, publish, schedule, deploy or payment tool: mail send, `engine email send`, `engine gate` approvals, social post, Shopify or other store writes, Stripe, `git push`, `gh pr`, a CMS or hosting upload;
- any write to client data, to zs-business, to `05-brand/**`, to `03-pipelines/aeo/org.json` or to `marketing-engine/08-audit/**`;
- a live search or capture: `bin/engine aeo track` without `--replay-baseline`, any live Google query, `queue add`, `queue drain`;
- a sign-in of any kind in a headless or stealth browser (R1);
- DeepSeek without a SPEND approval; a billed Anthropic or OpenAI host; any new vendor.

## Inputs

A ticket labelled "Agent ready" (or a hand-off from the Marketing Chief) names the run. The agent gets:

| File | Shape |
|---|---|
| `gap.json` (real run: one pick of `<run>/aeo/gaps.json`) | `prompt_id`, `prompt`, `slug`, `published`, `modified`, the public pages that may support an answer, and suggested questions |
| `org.json` | the shared Organization record in the `load_org` shape (`site`, `site_lastmod`, `og_image`, `site_pages`, `organization`, optional `copy`). The agent reads it and never edits it |
| `out/evidence/snapshots/<name>.txt` | one stored public page as plain text |
| `snapshots.json` | for each snapshot: `snapshot` (path under `<out>`), `url` (https), `fetched` (YYYY-MM-DD) and `sha256`. The agent copies these values and never computes or changes them |

Facts come only from these files. Anything a snapshot does not say is not on the page. Client data is read through zs-business only and never copied into any file here.

## Outputs

Everything the agent writes is in `<out>/pages/<slug>/`, in a local output folder outside git. In a real run the engine owns the folder under `marketing-engine/07-outputs/<run>/aeo/`. Nothing is written under `agents/`. The exact shapes below are what the lint reads.

`page.md`:

```
---
slug: <slug from gap.json>
title: <10 to 70 characters>
description: <50 to 200 characters>
prompt_id: <from gap.json>
published: <YYYY-MM-DD>
modified: <YYYY-MM-DD>
---
# <one H1, a statement>

<intro: one short paragraph>

## <A question that ends with a question mark?>
<the direct answer: one paragraph of 40 to 60 words>
```

- At least three `##` headings, every one a question ending in `?`. Each is followed at once by its answer paragraph: a paragraph, never a list. Count words as tokens of letters and digits (`&` is not a word).
- Keep the page plain: no links, no lists, no bold. An optional second paragraph under a heading is allowed; it is one more block of sentences that each need a claim row.
- Every sentence of the intro and of every paragraph is a row in `claims.md`, with the same words and punctuation. Write sentences that end in `.`, `?` or `!` and avoid abbreviations with a full stop inside a sentence.
- No price, currency amount, percentage, product name that is not approved, or banned phrase from `05-brand/claims.md` (for example: results, earn, income, revenue, profit, best in, number one, guaranteed, a `%` figure).

`evidence.md`: one block per quote, numbered `E1`, `E2`, ... with these five lines in this order:

```
## E1
- url: <https url from snapshots.json>
- fetched: <YYYY-MM-DD from snapshots.json>
- snapshot: <path from snapshots.json>
- sha256: <sha256 from snapshots.json>
- quote: "<words copied exactly from that snapshot, in one run of text>"
```

`claims.md`: a five-column table, one row per sentence and per schema fact, no `|` inside a cell:

```
| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | <the sentence exactly as on the page> | E1, E2 | quote copied; no model has checked it | [ ] |
```

- Write each claim in the quote's own words: a claim that adds an attribution, a number or a scope word the quote lacks is flagged by the later checks.
- Schema rows start with `[schema]` and carry the literal URL or fact: one for the logo URL, one for each `sameAs` URL, and one each for the Organization description, founder and address. Each cites an evidence entry whose quote contains that URL or fact.
- The last column holds `[ ]` in every row. An agent never writes a tick.

`engine aeo build` then writes `index.html` and `schema.jsonld` beside `page.md`. Those are engine output, not hand-written.

## Check

Run from `marketing-engine/`. A fixture run and a real run use the same two commands. `--org` needs an `--out` folder outside any git checkout (the engine refuses it otherwise); a real run for the studio's own site uses the default `org.json` and no `--org`.

| Command | Pass |
|---|---|
| `bin/engine aeo build --out <out> --org <org.json>` | exit 0 |
| `bin/engine aeo lint --out <out> --org <org.json> <out>/pages/<slug>` | exit 0 and a `PASS` line with all checks passed (exit 1: a check failed, the failing check is printed; exit 2: no page found) |

Always pass `--out`: the default output folder is inside the engine tree. Lint proves the page is well formed, that every sentence is a claim row, that each quote is in its stored snapshot with a matching SHA-256, and that the JSON-LD matches. It cannot prove a quote means what the claim says.

One failed lint gets one repair call (Opus 5.5 medium in a real run) with the lint output. A second failure is reported, not retried.

Later checks, not part of a fixture run: `bin/engine aeo claim-check --sol --jev-file <file>` shows 0 unsourced claims; `bin/engine aeo preview-check` meets the stated score; `bin/engine aeo lint --require-tick` passes only after a person has ticked every row; `bin/engine aeo track --replay-baseline` still prints the stored baseline.

## Gates

The six hard gates (each needs a person's yes for the exact action): a send to a real person; a public post or a public publish; new spend; a write to client data; destroying data that has no backup; credentials or MFA that are not in ZS Vault.

The rules that do not bend (BRIEF.md section 6):

- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action.
- Client records and brand kits live in zs-business only, never in this repo (R7).
- Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
- Every ticket says what "done" looks like. One review round, then escalate.

This role's own gates:

- Publishing is a person's. The engine has no publish path, and this role never uploads a page.
- Every `claims.md` tick belongs to a person (`[x] Name YYYY-MM-DD`). The agent leaves every tick empty and reports the pending count.
- The agent never names the product or a price, never edits `org.json` or the brand files, and never writes a missing engine up as 0.

## Fixture run

Fixture run 1 is in `agents/fixtures/seo-aeo-writer/run-1/` (`run.md` has the date, model, commands and exit codes). Inputs are invented: a made-up stoneware studio on a `.example` domain, with public pages stored as text. One call to `claude-sonnet-5-5` wrote the page, then the engine build and lint ran on it from a scratch folder outside git. No web fetch, no claim-check, no preview-check, no Jev call. Status: fixture run done, waits for Devin's approval (ZAB-18 done-when).

# Runbook: paid AEO audit (SS-035, ZAB-156)

For Devin and zab-master. A person reads this with the client waiting.
It states what the code in `tools/aeo` and `tools/aeo-fix` does on `origin/main` d4cd482 (2026-11-28).
It does not state what the spec wants. Where a tool is missing, the runbook says "Not built yet".
Where no person has decided, the runbook says "not decided" and names the decision it waits on.
The runbook does not make a rule of its own.

Dates are YYYY-MM-DD. Paths are absolute. `<slug>` is the client slug. `<ev>` is the evidence store.
Every `python3 -m zs_aeo ...` command runs from `/Users/zerosum1/projects/braindead-business-plan/tools/aeo`.
Every `python3 -m zs_aeo_fix ...` command runs from `/Users/zerosum1/projects/braindead-business-plan/tools/aeo-fix`
(the module is not found from any other folder).

## 1. Purpose and rules

This runbook takes one $500 audit from a signed consent record to a delivered report.
The tools capture and score. A person decides, sends and refunds.

- R1: Camoufox never signs in. No cookies, no accounts.
- R2: Logged-in work runs only in EGO Lite, and a person starts it.
- R5: Every send to a real person needs a person's yes for that one send. A signed consent record must exist before any capture.
- R6: No new spend without Devin.
- R7: Nothing about a client or prospect goes into any git repo. This repo is public. The evidence store stays outside git. Every `--out` path in this runbook is outside every git tree.

The invented client `fixture-co` (site `https://fixture-co.example/`) is the only client named in this file.

## 2. Before you start (hard gates)

A person must say yes, for the exact action, before each of these:

- A send to the client (the report, any message, the test inquiry).
- A public post.
- A new spend (a paid plan, a new account that costs money, a top-up).
- A refund. A refund is a person's action. No tool issues one.

Set the store on every shell. A real audit uses the real store:

```
export ZS_AEO_EVIDENCE=/Users/zerosum1/zs-evidence/aeo
```

If you leave `ZS_AEO_EVIDENCE` unset, the default is also the real store. Set it anyway, so the command shows which store it uses.
A dry run or a training run uses a scratch folder and never the real store. Export the path (a bare assignment is not exported, so the CLI would fall back to the real store), then check it:

```
S=$(mktemp -d)
export ZS_AEO_EVIDENCE="$S/ev"
python3 -m zs_aeo evidence init
python3 -m zs_aeo evidence path
```

`evidence path` must print the scratch folder (macOS may show it as `/private/var/...`). Stop if it prints `/Users/zerosum1/zs-evidence/aeo`.

Only zab-master runs `queue add` and `queue drain` against the real store.
Never run `queue drain` or `indexcheck` in a dry run. Both reach Google.

## 3. Consent record (R5)

Put two files in `<ev>/clients/<slug>/consent/`:

| File | Content |
|---|---|
| `<YYYY-MM-DD>-<ref>.pdf` | The signed agreement. |
| `<YYYY-MM-DD>-<ref>.json` | `{"date": "YYYY-MM-DD", "origin": "https://<host>"}` |

Rules the code checks (`zs_aeo/queue.py`, `consent_file` and `probe_authorized`):

- `<ref>` starts with a letter or digit, then letters, digits, `.`, `_` or `-`. At most 81 characters.
- The date in the file name must be a real date. It is the consent date and it starts the SLA clock (section 10).
- The folders `clients`, `<slug>` and `consent` must exist and must not be symlinks. The PDF must be a regular file, not a symlink.
- The sidecar `origin` is `https`, host only, no path (a trailing `/` is accepted). It must equal the origin of the audited `site_url`: same scheme, host and port.

What each file turns on:

| Present | Result |
|---|---|
| Nothing named by the ref | `queue add` refuses (exit 2). |
| PDF only | The audit and the queue add work. The site audit runs **without** the bot probe. |
| PDF and a valid sidecar with a matching origin | The site audit in run 1 also runs the bot probe. |

The bot probe fetches the home page 14 more times with AI-bot user agents. The audit file `out/audit.json` records `"bot_probe": true` or `false`.
The drain checks the PDF again before each run. If the PDF is gone, the job becomes `blocked` and stops.
A person never types `--bot-probe-with-written-consent` by hand without this record.

The PDF holds the agreement terms: the bot-access consent line, the SLA, the refund terms, and a line that public prompts go to third-party AI services.
The agreement text and its place are SS-021 (ZAB-148), a person's task. Not built yet: the payment links (section 11).

## 4. Client files

All files sit in `<ev>/clients/<slug>/`. A slug matches `[a-z0-9][a-z0-9._-]{0,80}`.

| File | Content |
|---|---|
| `config/prompts.json` | The queue spec (below). |
| `config/brand.json` | `{"name", "domain", "aliases", "weak_aliases", "competitors"}`, the shape of `tools/aeo/configs/*.json`. `name` and `domain` are required. `track` and `import-ui` read it, through the global `--brand` flag (section 7). |
| `config/facts.json` | Verified facts for the JSON-LD snippet (section 8c). |

`config/prompts.json` is one JSON object:

- `site_url`: required for a paid audit. `https`, with a valid host. The queue refuses anything else.
- `cell`: `{"id": "<slug>", "kind": "maker"}`. Use kind `maker` (section 12).
- `surfaces`: `["google_ai_overview", "google_ai_mode"]`. Leave it out and the paid-audit default is the same two.
- `prompts`: 12 prompts, each `{"id": "p1", "type": "category", "q": "<question>", "subject": null}`. An `id` matches `[a-z0-9-]+` and is unique. `q` is not empty.
- `index_queries`: leave it at 0 or leave it out. The queue accepts 1 but does not run or count it (section 6).

12 prompts is the spec's number. The queue does not enforce 12. A person checks the count.
Twelve prompts on two surfaces make 24 queries per run.

## 5. Queue add

Use this command with the real store set (section 2). A dry run never runs it: `queue add` writes to whichever store `ZS_AEO_EVIDENCE` names, and a real job there is drained.

```
cd /Users/zerosum1/projects/braindead-business-plan/tools/aeo
python3 -m zs_aeo evidence path   # must print the store you mean
python3 -m zs_aeo queue add --priority paid_audit --client <slug> --consent-ref <ref>
```

It prints one job id (`aeo-<12 hex>`) and exits 0. One job covers both runs. It is due today unless you pass `--due YYYY-MM-DD`.

`queue add` refuses, prints `error: ...` and exits 2, when:

- `--consent-ref` is missing.
- The ref names no `<date>-<ref>.pdf` in the client's consent folder.
- `site_url` is missing or is not `https`.
- `prompts.json` is unreadable or fails the capture checks (duplicate prompt id, bad surface, empty prompts).
- A job for the same client and priority is already `queued` or `started`.
- Any job for the same client and priority that is no longer open (complete, failed or blocked) has the same due date. Use another `--due`, or wait a day.

Check the job:

```
python3 -m zs_aeo queue list
python3 -m zs_aeo queue list --json
```

In the JSON, `consent_ref` must be non-empty, `queries` must be 24 and `status` must be `queued`.

## 6. Two capture days (the queue runs two runs)

zab-master runs the drain. Until the launchd job exists, zab-master starts it by hand.

```
python3 -m zs_aeo queue drain
```

Not built yet: the daily 05:30 launchd job (SS-043, ENG-296). `launchctl list` shows no `com.zs.aeo` capture job on 2026-11-28.

What one job does:

- Run 1: the site audit (`zs_aeo audit`, with the bot probe only when section 3 allows it), then 12 prompts on 2 surfaces = 24 Google queries.
  The audit result goes to `out/audit.json` in the run folder.
- Run 2: the same 24 queries. It is due the day after run 1 is done. Never the same day.
- Run folders: `<ev>/clients/<slug>/runs/<YYYY-MM-DD>/<run id>/`.

Budget (one ledger, `zs-google-budget`; read it with `/Users/zerosum1/bin/zs-google-budget status --json`):

- A day is a calendar date in America/Los_Angeles. The queue has no weekday logic.
- The cap is 30 on 2026-11-28. The drain reads the cap from the ledger.
- Admission (`_claim`): a run starts only when its query count (24) is at most the cap and at most the grants left today.
  A resumed run counts all 24 again, not only the queries that remain.
  A paid audit has no reserve held back. Jobs run in the order priority, due date, add order.
- Other users of the ledger take grants too. On 2026-11-28 the ledger showed 23 used and 7 left. A run is not admitted on such a day.
- Measured 2026-11-28: every live query drew 2 grants. So one run needs about 48 grants, two runs about 96.
  At 30 grants a day, one run takes two Studio days (15 queries, then 9). Run 2 is due the day after run 1 is done.
  Two runs need **four capture days** when no other paid audit is queued. The count drops if Google stops serving the JS-check page first
  (a reload costs one more grant).
- The capture stops with exit 75 when the budget refuses a grant, a CAPTCHA shows, or Google blocks the page or redirects to a sign-in.
  The job stays queued, due the next day. The next drain resumes in the same run folder and skips queries that are already scored.
- The capture ends with an error when two rows in a row are unscored. The job then fails. The first failure retries the same run the next day.
  The count of failures is per job, not per run: two failures anywhere end the job (`failed`). A failed job posts to `#agent-alerts`.
- The drain exits 0 (done or cap reached), 1 (error, corrupt queue, or two failed jobs in a row), 3 (another drain runs) or 75 (cool-down, CAPTCHA or capture stop).
  On exit 75 do not retry the same day.
- A complete job posts one line to `#agent-inbox`. A blocked or failed job posts to `#agent-alerts`.
- The drain owner must start run 1 on business day 0 or 1 to keep the 5-day SLA (section 10).

After each run is done, check it. Find the run folder with `ls <ev>/clients/<slug>/runs/*`, then:

```
python3 -m zs_aeo evidence verify <run dir>
```

It must print `OK` and exit 0 for each run. A `MISMATCH` line means the run is not good evidence. Stop and tell zab-master.

`OK` only proves the folder is intact. The queue also seals a run of a terminally failed job, and `indexcheck` seals its run even after an error or a controlled stop. So also check the outcome:

- For a queue run: `queue list --json` shows the job's `runs_done` one higher than before (1 after run 1, 2 after run 2) and a `status` that is not `failed` or `blocked`. Use the job id that `queue add` printed, not another job's row.
- For `indexcheck`: the command exited 0, and the output file has a definitive `google` and `bing` verdict (neither is `error`).

**Manual index check (the queue does not run it yet).** `queue.py` has a TODO: `index_queries` is not admitted (`run_queries`, SS-031).
After run 1 is done, a person with zab-master does this:

1. Read the ledger. `remaining` must be at least 1. Plan for 2 grants: the Google lane drew 2 per query on 2026-11-28.
   The day run 1 finishes has spare grants (about 12 at 30 a day).
2. Run it with a path outside git:

```
python3 -m zs_aeo indexcheck --scope clients --client <slug> --domain <domain> --out <ev>/clients/<slug>/indexcheck.json
```

Flags: `--domain` and `--out` are required. `--scope clients --client <slug>` files it under the client and uses priority `paid_audit`.
`--force` replaces an existing `--out`. The command refuses an `--out` inside a git tree and exits 2 before any query.
Do not use `--google-search-url`, `--bing-url` and `--bing-state`: they are for tests. Leave `--bing-gap` at its default.

- It runs one `site:` query on Google through the capture lane and one anonymous, paced GET on Bing.
- It opens its own run folder (not run 1's). Verify that folder too.
- Exit 0: both verdicts are definitive. Exit 75: a clean stop (CAPTCHA, budget or block). Do not retry the same day. Exit 1: another failure. Exit 2: bad arguments.
- A person can replace either verdict in the output file by hand.
- The file name `indexcheck.json` is this runbook's choice. The place the report builder reads it from is set by ZAB-151.

Total per audit: 48 queued queries (24 per run) plus 1 manual index query on Google.

## 7. Other lanes

The Codex agent with web search and Claude with web search come from `track`. They need no sign-in by a person at run time.

```
python3 -m zs_aeo --brand <ev>/clients/<slug>/config/brand.json track --prompts <list file> --lanes chatgpt claude_web --out <file outside git>
```

Traps, from the code:

- `--brand` is a global flag. It goes before `track`. The default brand and prompts are the agency's own. Always pass both.
- `--prompts` takes a plain JSON list of `{id, type, q}`. The client's `prompts.json` is an object, so it fails. Make the list first, in a folder outside git:
  `python3 -c "import json,sys;print(json.dumps(json.load(open(sys.argv[1]))['prompts']))" <ev>/clients/<slug>/config/prompts.json > <list file>`
- Lane names: `chatgpt` is the "Codex agent with web search" (never call it "ChatGPT app"). `claude_web` is "Claude with web search".
  The lane `claude` has no web search. Do not use it as the web-search surface. The lane `gemini` has none either.
- `chatgpt` exits 3 before any lane runs, so `--lanes chatgpt claude_web` gives nothing until the login exists. Until then run `--lanes claude_web` alone. The login lives in the dedicated Codex home (`~/.config/zs-aeo/codex-home`). That login is SS-005 (ZAB-137), done through EGO Lite by a person.
  If Codex needs a paid plan, stop and ask Devin (spend).
- `track --out` has no git guard. Choose a path outside git yourself.
- `track` writes `--out` before it checks the lanes. If every prompt fails on a lane, it prints `error: every prompt failed on <lane>` and exits 4, and the file still exists. Use the file only after exit 0. Read the `errors` count that `track` prints for each lane: a lane with a high error count is not a measurement.
- The lane `openrouter` is metered. Using it in an audit is a spend call: not decided (Devin).
- Where lane output is filed: not decided. The spec names no place, and the report builder (ZAB-151) is not built. Until it is decided, write to a path outside git and note the path on the ticket.

**D11 (decided 2026-11-28).** EGO Lite captures for a paid audit run only on the dedicated agency accounts, never on Devin's accounts, and a person starts every run (R2).
Until those accounts exist, a paid audit uses the CLI lanes and Camoufox only. Accounts, credentials and any paid plan are Devin's call (spend).
Free tiers only. Credentials stay in ZS Vault.

- The EGO Lite scripts in `tools/aeo/ego/` are `perplexity.mjs` (free web UI) and `google_ai_mode.mjs` (signed in).
  The Google surfaces of a paid audit come from the queue, not from `google_ai_mode.mjs`.
- Not built yet: a ChatGPT app capture. The folder has no script for it and `import-ui` has no ChatGPT engine.
- Scoring an EGO Lite capture uses `python3 -m zs_aeo --brand <ev>/clients/<slug>/config/brand.json import-ui --engine perplexity --raw <raw file> --prompts <list file> --out <file outside git>`.
  Without `--brand` it scores against the agency's own brand. `import-ui --out` has no git guard (like `track --out`): choose a path outside git yourself (R7).

## 8. Person steps

**a. GBP review.** A person fills `<ev>/clients/<slug>/gbp.json`, seeded from the Places data the capture saved. Layout set by ZAB-151.

**b. One test inquiry.** A person sends one inquiry through the client's own form, and only after the signed consent exists.
It is a send to a real business, so a person says yes to that send first (R5). The result goes in `<ev>/clients/<slug>/inquiry.json`:
sent at, reply at, channel. Layout set by ZAB-151.

The report build must fail with a named reason when `gbp.json` or `inquiry.json` is missing. Never guess a missing file.
Not built yet: that build (section 9).

**c. JSON-LD snippet.**

```
cd /Users/zerosum1/projects/braindead-business-plan/tools/aeo-fix
python3 -m zs_aeo_fix jsonld --facts <ev>/clients/<slug>/config/facts.json --out <ev>/clients/<slug>/jsonld.json
```

- `facts.json` is `{"schema_type": "Organization" or "LocalBusiness", "facts": {<field>: {"value", "source_url", "confirmed_by"}}}`.
  Fields: name, url, description, logo, telephone, email, address, openingHours, priceRange, sameAs.
  `openingHours` and `priceRange` are written only for `LocalBusiness`.
- A field with no value, no `source_url` or no `confirmed_by` is left out. The command prints `left out: <field> (<reason>)` on stderr. Read every line.
  `name` is required. Without a verified name the command stops and writes nothing.
- A scraped value is never adopted. Optional: `python3 -m zs_aeo homefacts --url <site_url> --out <file outside git>` fetches `robots.txt` and the home page
  and lists candidates. A person confirms each value and adds it to `facts.json`.
- Add `--script` to wrap the result in a `script` tag for pasting into a page.
- `--out` inside a git tree is refused. So is an `--out` that is the same file as an input.

**d. Walkthrough.** A person walks the client through the report. The format is to decide by Devin: not decided.

## 9. Report and delivery

- Not built yet: `python3 -m zs_aeo_report audit` (SS-030, ZAB-151; it depends on ZAB-144). `tools/aeo-report` does not exist on main.
  This includes the claim lint, the verbatim gate and the check that fails on `captcha`, `incomplete` or `location_mismatch` rows.
- Not built yet: the hosted report page (SS-034, ZAB-155). Decision D12 picks a private bucket in the existing Supabase primary org.
  Until the page exists, delivery is the PDF.
- Until the builder exists, a person builds nothing by hand and sends nothing without approval.
- A person sends the PDF only after Devin approves that send (R5).
- The 90-day re-run is for Sprint and Care buyers only. A $500 audit alone gets none.

## 10. SLA clock

The SLA is 5 business days from the consent date.

- Day 0 is the consent date (the date in the consent file name). A business day is Monday to Friday.
- Holidays: not decided (Devin).
- The queue counts calendar days, not business days. Whether the drain runs on Saturday and Sunday: not decided (SS-043, ENG-296, not installed).
- Capture needs four capture days (section 6, measured 2026-11-28). The spec's "two capture days, three days of margin" is out of date for the code on main.

Worked example, invented dates. Consent date Monday 2026-12-07 is day 0. Day 5 is Monday 2026-12-14.

| Run 1 starts | Capture days | Run 2 done | Days left to build and send |
|---|---|---|---|
| Day 0, Mon 2026-12-07 | 12-07, 12-08, 12-09, 12-10 | Thu 12-10 (day 3) | Fri 12-11 and Mon 12-14 |
| Day 1, Tue 2026-12-08 | 12-08, 12-09, 12-10, 12-11 | Fri 12-11 (day 4) | Mon 12-14 only |
| Day 2, Wed 2026-12-09, drain runs on weekends | 12-09, 12-10, 12-11, 12-12 | Sat 12-12 | Mon 12-14 only (day 5) |
| Day 2, Wed 2026-12-09, no weekend drain | 12-09, 12-10, 12-11, then Mon 12-14 | Mon 12-14 (day 5) | None: the report is late unless it builds the same day |

So the drain owner must start run 1 on business day 0 or 1. This holds only when no other paid audit is queued ahead and the ledger has at least 24 grants left on every admission day: the start day, each resume day (a resume counts all 24 again) and the day run 2 starts.
The report build and the person steps (section 8) also need time inside the 5 days. How long they take is not known: the builder is not built.

## 11. Refund triggers

A person decides and issues the refund. Two triggers:

1. The report is late against the SLA (section 10).
2. The report has zero verified leaks. A verified leak is a finding with a quote, a URL or a check value that passes the verbatim gate.

Not built yet: the verbatim gate (ZAB-144). How a person checks a leak before the gate exists: not decided (Devin).

Agency payment links wait for SS-020 (ZSB-90, patch the ZSB `processor.ts`) and SS-021 (ZAB-148). Until a link exists, nothing is charged and no refund exists.
How a refund is paid once links exist: not decided (waits on SS-020 and SS-021).

## 12. Location rule: decision pending

Facts from the code today (not a rule):

- A `local` cell needs a non-empty `city` and `region`. A `maker` cell has no location check. Its rows record the label only.
- The capture sends no location setting. The URL carries only `hl` and `gl`, from the job or `config/studio.json`. `studio_region` is written into the raw file and nothing else.
- For a `local` cell, the capture reads the location label on the page (`location_ok`). The label must name the cell's city, and the cell's state when the cell has one.
  An empty label counts as a mismatch. A mismatch row has the state `location_mismatch`, and its grant still counts.
- Per zab-master (2026-11-28): a `local` cell captured from outside its city loses its AI Mode rows, because that surface shows no location label.
- The spec says the report build fails a surface that has any `location_mismatch` row. That build is not built yet.

Decision pending: ZAB-168, and Devin's answer on the location rule. It is not logged in `/Users/zerosum1/projects/braindead-business-plan/meeting/decisions.md`.
This runbook states no rule for a client whose answers depend on a city. The tested path is a `maker` cell.

## 13. Checklist

Tick each line, in order.

1. The signed agreement exists. (person)
2. Consent PDF and sidecar are in `<ev>/clients/<slug>/consent/` (section 3). (person)
3. `prompts.json` (12 prompts, `site_url`, kind `maker`), `brand.json` and `facts.json` are in `config/` (section 4). (person)
4. `ZS_AEO_EVIDENCE` is exported and `evidence path` prints the real store. (zab-master)
5. `queue add --priority paid_audit --client <slug> --consent-ref <ref>` printed a job id; `queue list --json` shows the ref, 24 queries, `queued` (section 5). (zab-master)
6. Consent date is day 0. Run 1 starts on day 0 or day 1. The ledger has at least 24 grants left that day (section 6, section 10). (zab-master)
7. `queue drain` runs until run 1 is done: the job's `runs_done` is 1 in `queue list --json` and `evidence verify <run dir>` prints `OK` (section 6). (zab-master)
8. Manual `indexcheck` ran once after run 1, exited 0 with no `error` verdict; its run folder verifies (section 6). (person with zab-master)
9. `queue drain` runs until run 2 is done: `runs_done` is 2, the status is not `failed` or `blocked`, and `evidence verify <run dir>` prints `OK` for run 2. (zab-master)
10. `track` exited 0 (not 4), the per-lane error counts were read, and it ran with the client's brand and prompt list: `--lanes chatgpt claude_web` when the Codex login exists, else `--lanes claude_web` alone (section 7). (zab-master)
11. EGO Lite captures: only on the agency accounts, only if they exist, started by a person (section 7). (person)
12. `gbp.json` is filled (section 8a). (person)
13. One test inquiry sent after the signed consent, with a person's yes; `inquiry.json` is filled (section 8b). (person)
14. JSON-LD snippet built; every `left out:` line read (section 8c). (person)
15. Report built. Not built yet (section 9). A person checks the report against the evidence. (person)
16. Devin approves the send. A person sends the PDF (section 9). (person)
17. Walkthrough done (section 8d). (person)
18. Check the SLA date and the two refund triggers. A person decides any refund (section 11). (person)

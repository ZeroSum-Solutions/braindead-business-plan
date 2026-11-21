# script

The daily scripts for the first week (P04, SPEC P3): eight cut sheets, Day 1 to Day 8 (2026-11-23 to 2026-11-30), each tied to a
real event, each reviewed by GPT-6.1 Sol and Gemini 4 Neon, each gated by `engine script lint`.

## Commands

    bin/engine script lint [PATH...] [--no-critique] [--no-events] [--json]   # default: 07-outputs/acceptance-01/week
    bin/engine script week [--out DIR] [--fresh] [--rehearsal] [--from 2026-11-23]                 # whole pipeline for one batch
    bin/engine script facts                                                    # print the fact pack
    bin/engine script verify-planted                                           # the planted bad script must fail

DeepSeek is metered and fail-closed. It runs only when a person's SPEND approval covers it (`lanes.deepseek_request(scope)` makes
the request; `engine gate register --action spend` records it) and the parent holds the key
(`zsvault run --env DEEPSEEK_API_KEY=deepseek_api_key -- bin/engine script week`). Without an approval, Sonnet writes the 50 variants
and `hooks.json` records `generator` (lane, model, why). Spend reconciliation (2026-11-20). The 8 DeepSeek rows in `data/spend.jsonl` (2026-11-19 13:36-13:53 UTC, run
`script-20261119T133442Z-9f1c74`, `hook-variants-day01..08`, $0.05 each, $0.40 in total) were spent with NO approval. Their
`approved_ref` cites the DeepSeek "standing default" in `~/.claude/billing-lanes.md`; that file says which vendors are allowed,
it is not a person's SPEND approval for this engine, and the engine rule (above) needs one. No approval existed at the time and
none can be made after the fact: a later approval would not make the spend approved. `spend.jsonl` is append-only and is not
edited. What is owed: Devin reads this note and says he accepts the $0.40 as an unapproved past spend; a person may append a
correction row that marks those 8 rows `unapproved` with his note. Since this note, the lane is fail-closed (no approval, no call).
The week folder holds `day-NN.md`, `day-NN/critique.json`, `day-NN/hooks.json`, `scripts.json`, `manifest.json` and `_work/` (resume cache).

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 fact pack | `script/corpus.py` (pure code) | decisions log, merged PRs, AEO baseline, build records, launch plan | 57 facts with ids, dates, links | script | none |
| 2 mine | Claude Sonnet 5.5, then code checks | fact pack | `events` rows (ids, dates, numbers and cut rules checked against the pack) | script | none |
| 3 plan | Claude Opus 5.5, Jev gates | events | 8 plan items (pillar, format, ending) and `ideas` rows | script | none |
| 4 hooks | embeddinggemma, DeepSeek V4.1 Flash, code filter, Jev, Grok | idea, 5 nearest outlier hooks | 50 variants, filter counts, gate answers, pair rank, one final hook, `hooks` row | script | a person's live SPEND approval (DeepSeek is metered; without one Sonnet writes the variants) |
| 5 draft | Claude Sonnet 5.5 draft, Opus 5.5 final pass, lint repair loop | event, facts, hook, format | cut sheet sections JSON, front matter by code | script | none |
| 6 critique | GPT-6.1 Sol and Gemini 4 Neon in parallel, Opus 5.5 merge | cut sheet, facts | `critique.json` (both reviews, accepted changes with applied text, rejections with reasons) | script | none |
| 7 write | code | all of the above | `day-NN.md`, `scripts.json`, `manifest.json`, `scripts` rows, `07-outputs/scripts/2026-W48/` | script | a person approves each script before it is recorded |

## Batches and later weeks

`--from DATE` (a Monday, or any day) runs from that day through the next Monday and stops at Day 66. A Monday start runs 8 days
(Day 1 to Day 8); a later start gives `week-dNN` (for example `week-d09` for 2026-12-01) beside `week`. Facts already used in a
sibling `week*` folder are excluded, so every batch mines fresh events. Meagan is on camera only in the first or the last video,
and only the one she said yes to (`rules.json` `meagan_on_camera_days`; empty until a person records her yes, so S15 refuses her by default). Every Monday
after Day 1 is the recap.

## Cache and manifest

Each step stores its output in `_work/` (`_work-rehearsal/` for rehearsal runs) with a `.fp` sidecar. The fingerprint holds the batch,
brand and claims files, role prompts and the step's own inputs, so a changed input runs the step again. `manifest.json` hashes the
inputs and lists every output (script, critique, hooks, batch sheet, index).

## Rules

- Every idea passes the idea gates; a blocked or unresolved gate sends the plan back once, then stops the week.
- A hook passes the code filters and the Jev gates hype, promise, two_viewer and supported (the facts back every claim). If Jev is
  down the day stops. The planner's seed goes through the same checks.
- The merge editor must decide every finding (accept with applied text, or reject with a reason). An undecided finding is asked
  again, then fails the day. A false hook may be replaced everywhere only if the new hook passes the same checks; if not, the old
  hook stands and `critique.json` records `hook_change_refused`.

- Code writes the front matter, ids, dates and the evidence list. A model only writes sections.
- Every event needs an https evidence link or a `human:` note that names the local file (cut rule 9).
- Hook: 7 words or fewer on screen, 2 seconds or less spoken. Ending: a real question or tomorrow's stakes. No begging.
- A merged change must appear word for word in the final script, or be rejected with a reason.
- A merge that breaks the lint is dropped; the linted draft stands and the critique says so.
- Lint codes: S01 sections, S02 pillar, S03 hook length, S04 spoken hook, S05 opener, S06 word range, S07 plain text, S08 ending,
  S09 begging, S10 evidence, S11 cut rules, S12 shots, S13 two endings when unknown, S14 critique, S15 Meagan on camera, W01 scripts in the batch, W02 pillars (up to four, fewer in a short batch).

## Done check

`bin/engine script lint` exits 0 for day-01.md to day-08.md with at least 4 pillars, and `bin/engine script verify-planted` exits 0.

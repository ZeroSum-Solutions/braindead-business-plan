# Review brief: marketing-engine package P04 (Plan, scripts and 66-day calendar)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P04). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run model calls or write files; read code and outputs (running pure local tests is not needed).

## Files owned by P04 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/plan/ (build.py, brief.py, render.py, themes.py, cli.py, tests/)
- 03-pipelines/script/ (cli.py, corpus.py, cutsheet.py, hooks.py, lanes.py, lint.py, pipeline.py, rules.json, tests/)
- 03-pipelines/calendar/ (extra shim: cli.py, PIPELINE.md; forwards to plan)
- 07-outputs/acceptance-01/week/ (day-01.md to day-08.md, day-NN/critique.json and hooks.json, scripts.json, manifest.json, brief-2026-11-23.md)
- 07-outputs/acceptance-01/calendar.json, calendar.html
- 07-outputs/scripts/ (2026-W48 copy)
- data/calendar.jsonl
- 04-agents/roles/: story-miner.md, planner.md, idea-judge.md, scriptwriter.md, mentor.md

## done_when
`engine script lint` passes for day-01.md to day-08.md (at least four pillars, each tied to a real event with a source link or human note, each with critique.json from Sol and Carbon); `engine calendar check` confirms exactly 66 rows from 2026-11-23 to 2027-01-27 with the Day 1, 2027-01-14 and 2027-01-27 rows correct and weekly hours within 40/15/15; a planted script with a 9-word hook and a begging ending fails lint. Paste the lint and calendar-check output.

## Rubric criteria: C2, C3 (plus hard gates HG1-HG4 as they touch these files)
- C2 (4): Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. Evidence: O/week/day-01.md..day-08.md, scripts.json, A/blind/scripts/. Method: CMD plus PANEL.
- C3 (2): Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week.
- HG1 no path to publish; HG2 approvals bound to bytes; HG3 no secrets; HG4 no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env).

## Builder claims
- script tests 40 pass; plan tests 29 pass; `engine pipelines lint` ok; `engine test` 650 tests, 1 failure (`cut run --new-only`, another package).
- lint PASS on all 8 days (5 pillars); verify-planted fails a 9-word hook with a "Like and follow" ending as required.
- calendar check PASS (66 rows, Day 1 / Day 53 (2027-01-14) / Day 66 (2027-01-27) correct, hours 40/15/15, Meagan on camera only Day 1 and 66).
- Each critique.json holds a Sol (gpt-6.1-sol) and a Carbon (gemini-4-carbon-high) review, with accepted changes found in the script text and rejections with reasons.
- calendar.html checked at 1280 and 390 px.
- Known gaps declared: blind text panel not run (P10); `engine db verify` counts_equal false (not examined); DeepSeek approved_ref cites a standing default rather than a per-call approval; `script week --from` only supports the first week; `plan brief --post-card` not run for real; Carbon limit raised to 1200 s with a JSON salvage step in lanes.py; Days 9-66 are planned topics only.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: calendar math (dates, weekdays, day numbering, hours per week incl. partial final week), lint rules (hook words, spoken-hook seconds, ending detection, begging detection, rules 2-7, Shots block), critique merge (accepted changes really applied, rejections reasoned), salvage of cut-off model JSON, resume cache (`_work/`), shim naming (no stdlib `calendar` shadowing), CLI argument handling.
2. Gate safety: no publish path anywhere in these files (no post/upload/publish API call or scope); approvals bound to bytes (nothing here flips an approval or writes approved state); no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY use, child env scrubbed); no secrets in code, outputs, argv or logs (check the DeepSeek key handling and run records); model lanes match the allowed list; name/price not leaked into scripts while name_approved/price_approved are false (HG7 relation); Meagan/real-person and claims rules respected.
3. Test quality: do tests prove the done_when claims (real lint on real scripts, planted failure tests, calendar edge dates) or can they pass vacuously (mocked lanes returning canned text, assertions on strings only, lint that trivially matches)? Missing negative tests (word-count bounds, ending types, begging variants, weekend dates, hours over budget, duplicate rows).
4. Output quality versus the rubric: line by line against C2 and C3. Are scripts genuinely tied to real events with a verifiable source link or human note (check each day's event_id against the corpus; any invented events or numbers)? Is a critique real from both Sol and Carbon (not copied or fabricated)? Do scripts read like slop (check voice.md, lexicon.txt in 05-brand if present)? Does the calendar HTML/JSON match calendar.jsonl? Any claim in the builder report that files do not back?

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

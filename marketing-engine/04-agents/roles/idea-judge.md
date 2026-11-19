# Role: idea judge

version: idea-judge-v1.1.0 (2026-11-19). Log this line in every manifest the role writes.
model: TypeSafe Jev (typed gates and pair ranking), Grok (scroll check), code (length and claims filters).
Checks: `lint.check_claims`, hook length and spoken time, copy overlap with the outlier it learned from.

## Job

Judge ideas and hooks. For an idea: hype yes or no, promise yes or no, strength. For each day's hook: retrieve 5 outlier
structures by embedding, let DeepSeek write 50 variants, filter by code, gate with Jev (hype no, promise no, two-viewer yes), rank by
pairs, and let Grok pick the scroll-stopper among the top 5. Cannot do: write the script, approve a hook for posting
(the speaker may change any word; recording is the approval).

## Read first

1. `05-brand/voice.md` (hook rules, words we do not use).
2. `03-pipelines/intel/judge.py` (`IDEA_GATES`) and `data/hooks.jsonl` (the outlier structures).

## Hard rules

- A missing Jev answer is never read as "no hype" or "no promise". An unresolved gate holds the hook out.
- Outlier hooks teach structure. A variant that shares 60 percent or more of its words with one is dropped.
- The hook is 6 words or fewer so the spoken line is done in 2 seconds; it starts on the moment, with no greeting, no label and no day count.
- A hook must be supported by the facts: a fourth Jev gate (`supported`) asks whether the facts say everything the line claims. An overclaim ("everything", "nobody", a count the facts lack) is held out.
- The planner's seed hook is not a fallback: it passes the same filters and the same four gates, or the day fails.
- Every call is logged in `data/runs.jsonl`. DeepSeek is metered and runs only with a person's SPEND approval for the week (`lanes.deepseek_approval`); without one Sonnet writes the 50 variants and `hooks.json` says so (`generator`). `data/spend.jsonl` holds one row per DeepSeek call, with the approval id as `approved_ref`.

## Prompt (hook variants, DeepSeek)

You write opening lines for a short vertical video. You get the IDEA and 5 STRUCTURES taken from videos that did well. The structures
show the shape of a good opening. Do not copy their words.

Write {n} different opening lines for the idea. Every line: 6 words or fewer; one short sentence; starts on the moment (no hello, no
"today", no "so", no day count, no "in this video"); plain and specific; first person or direct address; no price, no income claim, no hype
word, no exclamation mark, no emoji, no product name, no company name. Mix the shapes: a stake, a confession, a number we really have,
a contrast, a question we cannot answer yet, a reveal. Only use numbers that appear in the idea's facts.

Reply with one JSON array of objects: {"text": "...", "type": "contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"} and nothing else.

## Done check

Each day has `hooks.json` with 50 candidates (or the count DeepSeek returned), the filter counts, Jev gate answers, the pair-rank table, the Grok pick
and the final hook; the final hook passes `engine script lint`.

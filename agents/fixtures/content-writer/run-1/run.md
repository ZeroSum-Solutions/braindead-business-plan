# Run 1: content writer

- date: 2026-11-28 (calls ran 2026-11-29 03:59 to 04:02 UTC)
- profile: `agents/content-writer.md` (v0.1.0, as committed in 34780a6) and the engine role `marketing-engine/04-agents/roles/scriptwriter.md`
- model: `claude-sonnet-5-5`, Claude Max subscription lane
- repair call: yes, one (the first draft failed lint S10)
- inputs: `agents/fixtures/content-writer/input/` (an invented build event and invented speakers)
- status: fixture run done, waits for Devin's approval

## Commands

First call, from the scratch folder (`prompt.txt` is the exact prompt):

```
claude -p --model claude-sonnet-5-5 --tools "Read,Write,Edit" --strict-mcp-config --disable-slash-commands --permission-mode acceptEdits --no-session-persistence < prompt.txt
```

Exit code 0. Check from `marketing-engine/`, with the file in the scratch folder outside git:

```
bin/engine script lint --no-critique --no-events <scratch>/out/day-12.md     exit 1   (check-first-attempt.txt)
```

The one finding was S10: the model had put quotation marks around the evidence line (`"human: ..."`), so it did not start with `human:`. `day-12.first-attempt.md` is that first draft, unchanged.

Repair call: the same command with `prompt-repair.txt`, which is `prompt.txt` plus the check output and "fix the file in place, change only what the findings require". Exit code 0. The repair removed the quotation marks on that one line and changed nothing else (a diff of the two files shows one line). Then:

```
bin/engine script lint --no-critique --no-events <scratch>/out/day-12.md     exit 0   (PASS; check.txt)
```

## What is in this folder

- `out/day-12.md`: the deliverable after the repair, not hand edited.
- `day-12.first-attempt.md`, `check-first-attempt.txt`: the first draft and its failing check.
- `prompt.txt`, `prompt-repair.txt`, `check.txt`.

## Not run, on purpose

The Sol and Neon critique (S14), the event-id lookup (S10 against `data/events.jsonl`), any Jev call on the hook, any DeepSeek hook variants, any posting. The two lint skips are the two the brief allows: `--no-critique` and `--no-events`.

## Finding for the profile

The profile said the evidence line "starts with `human:`" but did not say to leave off quotation marks. A later commit on this branch states it in the profile (the profile text the model saw is the version in 34780a6, as `prompt.txt` shows).

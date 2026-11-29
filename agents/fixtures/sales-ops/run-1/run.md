# Run 1: sales-ops

- date: 2026-11-28 (calls ran 2026-11-29 03:59 to 04:02 UTC)
- profile: `agents/sales-ops.md` (v0.1.0, as committed in 34780a6) and the engine role `marketing-engine/04-agents/roles/email-writer.md`
- model: `claude-sonnet-5-5`, Claude Max subscription lane, one call
- repair call: no
- inputs: `agents/fixtures/sales-ops/input/` (an invented lead, `ref:fixture-warm-1`, `.invalid` addresses)
- status: fixture run done, waits for Devin's approval

## Commands

The model call, from the scratch folder (`prompt.txt` is the exact prompt):

```
claude -p --model claude-sonnet-5-5 --tools "Read,Write,Edit" --strict-mcp-config --disable-slash-commands --permission-mode acceptEdits --no-session-persistence < prompt.txt
```

The tool set was cut to file read and write, so the run could not send, fetch or call another model. Exit code 0. The model wrote the source file and `claims.json` and said it had not run the build or lint.

The checks, from `marketing-engine/`, with `--src` and `--out` in the scratch folder outside git (full output in `check.txt`):

```
bin/engine email build --src <scratch>/out/src --out <scratch>/out     exit 0   (never --record)
bin/engine email lint <scratch>/out/*.eml                               exit 0   (PASS, 74/150 words)
```

## What is in this folder

- `out/src/warm-warm-referral-1.json` and `out/claims.json`: written by the model, not edited.
- `out/warm-warm-referral-1.eml`: the bytes `engine email build` made from the source.
- `prompt.txt`, `check.txt`.

## Not run, on purpose

`email build --record`, `email review --sol`, any Jev call, `email send`, `email pack`, `email preflight`, any suppression write. `claims.json` has no `eml_sha256`: that value exists only after the build, and a later review step binds it. Nothing was sent, and nothing can be: the only addresses are `.invalid`.

## Finding for the engine

The profile gave the id as `warm-<segment>-<n>`, which is the pattern in the engine's own `marketing-engine/06-templates/email/draft-skeleton.json`. Every warm segment already starts with `warm-`, so the id came out as `warm-warm-referral-1`. It is valid and the lint passes. The skeleton is engine code and is not edited from this slice: follow-up for zab-master.

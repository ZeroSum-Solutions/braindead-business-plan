# Run 1: SEO/AEO writer

- date: 2026-11-28 (calls ran 2026-11-29 03:59 to 04:02 UTC)
- profile: `agents/seo-aeo-writer.md` (v0.1.0, as committed in 34780a6) and the engine role `marketing-engine/04-agents/roles/aeo-writer.md`
- model: `claude-sonnet-5-5`, Claude Max subscription lane, one call
- repair call: no
- inputs: `agents/fixtures/seo-aeo-writer/input/` (invented; `.example` domains)
- status: fixture run done, waits for Devin's approval

## Commands

The model call, from the scratch folder (the profile, the role file and the inputs were copied there; `prompt.txt` is the exact prompt):

```
claude -p --model claude-sonnet-5-5 --tools "Read,Write,Edit" --strict-mcp-config --disable-slash-commands --permission-mode acceptEdits --no-session-persistence < prompt.txt
```

The tool set was cut to file read and write, with no MCP server and no skill, so the run could not fetch a page or call another model. Exit code 0. The model wrote `page.md`, `evidence.md` and `claims.md` and said it had not run the lint.

The checks, from `marketing-engine/` of the checkout, with `--out` and `--org` in the scratch folder outside git (full output in `check.txt`):

```
bin/engine aeo build --out <scratch>/out --org <scratch>/org.json          exit 0
bin/engine aeo lint --out <scratch>/out --org <scratch>/org.json <scratch>/out/pages/care-and-custom-orders-for-handmade-stoneware   exit 0 (PASS, 21/21 checks)
```

## What is in this folder

- `out/pages/<slug>/page.md`, `evidence.md`, `claims.md`: written by the model, not edited.
- `out/pages/<slug>/index.html`, `schema.jsonld`: written by `engine aeo build`. They carry `https://schema.org` (the JSON-LD context), the only line the leak scan hits here; it is not a client or prospect address.
- `prompt.txt`, `check.txt`.
- Not kept: the `preview/` site that `engine aeo build` also writes.
- To re-run the check, copy `../input/` and `out/` into one folder and run the two commands above with that folder as `--out` (the snapshots must sit under `out/evidence/snapshots/`).

## Not run, on purpose

`aeo claim-check --sol`, `aeo preview-check`, any Jev call, any web fetch, `aeo track`, `queue add`. All 22 claim rows still have an empty person tick (lint reports "pending person ticks: 22"); the ticks and the publish belong to a person.

## Notes for the reviewer

- The model reported that no snapshot states the country in `org.json` (`addressCountry: US`), so no claim row supports it. Lint does not require it. The fixture input is left as it was for this run; a person's tick is where that gap would be caught.
- The model added a fourth question (broken pieces) from the shipping snapshot beyond the three-plus the profile requires.

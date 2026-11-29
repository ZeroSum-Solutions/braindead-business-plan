# agents/fixtures/

Fixture inputs and fixture runs for the three role profiles in `agents/`. This repo is public, so every file here is invented. Nothing here comes from a real client, prospect, lead, person or address.

## What is invented

- Businesses use `.example` domains (the SEO/AEO fixture is a made-up stoneware studio at `fennel-flint.example`; its sameAs page is on `social.example`).
- Email addresses use the reserved `.invalid` name (the email lint rule E14 requires it, and nothing can be delivered to it). The sales-ops fixture reuses the existing fixture reference `ref:fixture-warm-1` from `marketing-engine/06-templates/email/fixture-directory.json`; that file is not edited.
- The AEO snapshots are made-up public pages stored as `.txt`. Their SHA-256 values are in `seo-aeo-writer/input/snapshots.json`, and the agent copies them into `evidence.md`.
- The content-writer day brief is a made-up build event with made-up facts and made-up speakers. The sales-ops lead record is a made-up person.
- File types are `.md`, `.json`, `.txt` and `.eml` only. No script, no image, no binary.

## Layout

```
agents/fixtures/<role>/input/    the invented inputs, exactly what the agent is given
agents/fixtures/<role>/run-1/    the deliverable, prompt.txt, check.txt and run.md of the first run
```

`run-1/` holds the deliverable as the model wrote it plus the engine's own build output where the check makes it (the `.eml`, `index.html` and `schema.jsonld`). Nothing was hand edited. Paths in text files were rewritten from the scratch folder and the repo checkout to `<scratch>` and `<repo>`; no other byte was changed.

## What a fixture run is

One local run of a profile on invented inputs, then that role's existing deterministic engine check on the output. Nothing live, nothing metered, nothing sent or published.

1. Copy the profile, the engine role file and the role's `input/` into a scratch folder outside git.
2. Build `prompt.txt`: a short run preamble (work only in this folder, read and write files only, the check runs afterwards, the profile wins over the role file), then the profile, the engine role file and every input file. Nothing else.
3. Make one call: `claude -p --model claude-sonnet-5-5 < prompt.txt` with the scratch folder as the working directory (Claude Max subscription lane, no billed API host). The tool set is cut to file read and write, with no MCP server and no skill, so the run cannot fetch a page or call another model. One repair call is allowed if the check fails, with the check output as the only new text. No hand edit of the output.
4. Run the role's check from `marketing-engine/` with `--out` (and `--org`) in the scratch folder, and save the full command output as `check.txt`, ending with `exit code: <n>`.
5. `run.md` records the date, model, commands, exit codes and whether a repair call was used.

Forbidden in a fixture run: `aeo track` without `--replay-baseline`, `aeo preview-check`, `aeo claim-check --sol`, `email review --sol`, any Jev call, any DeepSeek lane, `email send`, `email build --record`, any web fetch, any live Google query, `queue add` and `queue drain`.

Each run waits for Devin's approval. The approval is his, and ZAB-18 stays open until he gives it for each role.

# storyboard

One 15-second 9:16 ad storyboard (`zs.storyboard/1`) in; a job plan, captions (JSON and WebVTT), a HyperFrames
render plan, `rights.json` and `manifest.json` out. Each shot becomes two Higgsfield jobs: a frame, then an
image-to-video clip that starts from that frame. Jobs reach Higgsfield only through the spend gate, and
`create` never runs without Devin's SPEND approval for that exact job (ZAB-12, package `ZAB-12`).

## Commands

    bin/engine storyboard validate <storyboard.json>                  every refusal has a named code; exit 1 lists them
    bin/engine storyboard plan <storyboard.json> --out <dir> [--force]  write <dir>/<storyboard id>/ (job-plan, captions, render plan, rights, manifest)
    bin/engine storyboard cost <plan_dir> [--mock RESPONSES]          `higgsfield generate cost` per job (free); probe files are never overwritten
    bin/engine storyboard run <plan_dir> --job <key> [--mock RESPONSES]   one job: gate -> reserve -> create once -> bind -> wait -> download
    bin/engine storyboard fetch <plan_dir> --job <key> [--mock RESPONSES] wait for a created job and download it; never creates
    bin/engine storyboard status <plan_dir> [--json]                  one line per job (state, credits, job id) and the totals

`--mock RESPONSES` uses the fake client (`hfclient.FakeClient`) with a `zs.storyboard.mock-responses/1` file; it
starts no process and opens no socket, and every ledger row it causes goes to the rehearsal tables. Without
`--mock` the CLI client runs the `higgsfield` binary. Mock and live never share a plan folder.

The mock run works on any engine root. To try it without touching this checkout's `data/`, make a throwaway root:

    python3 03-pipelines/storyboard/tests/fixtures/make_root.py <tmp>/root --test-budget
    bin/engine --root <tmp>/root storyboard plan 03-pipelines/storyboard/tests/fixtures/storyboard-15s/storyboard.json --out <tmp>/sb
    bin/engine --root <tmp>/root storyboard cost <tmp>/sb/zs-agents-15s --mock 03-pipelines/storyboard/tests/fixtures/storyboard-15s/responses.json
    bin/engine --root <tmp>/root storyboard run <tmp>/sb/zs-agents-15s --job s1-frame --mock <same responses file>

Never run `cost`, `run` or `fetch` against the real engine root for a test: the spend gate writes to `data/`.

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 validate | `board.py` | `storyboard.json`, the CLI table, `06-templates/motion/<block>/params.schema.json` | a list of problems, each with a code | engine | none |
| 2 plan | `planner.py` | a valid storyboard, `--out` outside git, `07-outputs` and `assets/generated` | `job-plan.json` (two jobs per shot), `storyboard.json` (exact bytes), `inputs/*` | engine | none |
| 3 captions | `planner.py` | shot captions and times | `captions.json`, `captions.vtt` | engine | none |
| 4 render plan | `planner.py` | shots, caption blocks, clip lengths | `render-plan.json` (HyperFrames 0.9.70, 1080x1920 at 30 fps, no audio) | engine | none |
| 5 rights | `planner.py` | input rights, model ids | `rights.json`: run rights, input rights, one asset line per job with a `job_id` slot | engine | none |
| 6 cost probe | `higgsfield generate cost` (CLI form not checked against CLI 1.2.2) | prompt and params per job | `cost-probe-<key>.txt` (raw text, written before it is parsed); job state `probed` | engine | none (free) |
| 7 spend gate | `gate/spend.py`, `02-stack/budget.json` | credits from the probe, package `ZAB-12`, job id `sb-<id>-<key>-<prompt sha12>` | exit 3 and a `spend_request` with the `gate spend-register` command, or a reservation row in `data/spend.jsonl` | gatekeeper | **Devin SPEND approval per job** |
| 8 reserve | `gate/spend.py` (execute) | the approved request | the reservation row, re-read and checked (vendor, unit, job id, package, amount, approval, receipt) before create | engine | **Devin SPEND approval per job** |
| 9 create | `higgsfield generate create <model> --json` (CLI form not checked against CLI 1.2.2) | prompt, params, the frame for a clip | `create-raw-<key>.txt`; the job id parsed strictly (UUID, model and prompt match) | engine | **Devin SPEND approval per job** |
| 10 bind | `store.correct` of the reservation row | job id | the row becomes `higgsfield:<job id>` (the reservation stays as a superseded row) | engine | none |
| 11 wait and download | `higgsfield generate wait`, `generate get`, curl (https only) into a `.part` file | job id | `media/<key>.png` or `media/<key>.mp4`; job state `downloaded` | engine | none |
| 12 manifest | `_lib/manifest.py` | every file above | `manifest.json` re-hashed after each step, with a `higgsfield` entry per job id | engine | none |
| 13 render and post | HyperFrames, `engine handoff` | the render plan and media | not in this pipeline | a person | a person approves every public post |

## Job states

    planned -> probed -> reserved -> creating -> created -> downloaded

- `cost` probes `planned` and `probed` jobs; a second probe writes `cost-probe-<key>-2.txt`, never over the first.
- `run` moves one `probed` (or `reserved`) job forward. It refuses `creating`, `created` and `downloaded`: a job is
  created at most once. A crash in `creating` stays there; a person checks Higgsfield before anything else runs.
- `fetch` acts only on `created` jobs: it waits and downloads, and never calls `create`.
- A clip waits for its frame: the frame must be `downloaded` and its file must still match the recorded sha256.
- `plan --force` replaces a plan only while every job is `planned` or `probed`.

## Exit codes

| code | meaning |
|---|---|
| 0 | done (a second `plan` of the same storyboard without `--force` changes nothing and exits 0) |
| 1 | refused or failed: the message names the reason; nothing was created |
| 3 | needs Devin's SPEND approval: stdout holds `{"spend_request": ...}`; nothing was booked or created |

Over a budget cap is exit 1, not 3: an approval cannot fix it.

After exit 3: run `spend_request.register` as printed (it parses with `engine gate spend-register`; add `--post-card`
for a live card), Devin replies `approve <short digest>` on the card, then run `storyboard run` again. The reservation
row then carries `approved_ref`, and a gate `spend.receipt` binds that approval to the row before `create` is called
(`test_devin_approval_reaches_create_once` runs this whole path on the rehearsal ledger).

## Storyboard rules (`validate` codes)

| code | rule |
|---|---|
| schema | `schema` is `zs.storyboard/1`, the required fields are present, at least one shot |
| time, gap, overlap, total | shot times are finite, start before they end, follow on with no gap or overlap, and add up to `duration_s` (15) |
| clip-length | a shot is no longer than the clip model's `duration` |
| avoid | each prompt has an Avoid clause naming people, hands, faces, screens, interface, text and logos, and its positive part asks for none of them (`stills.broll.prompt_problems`) |
| audio | no audio, voice or music input, file or prompt word; `generate_audio` is `false` |
| rights | every input has a source, licence and scope |
| path | an image input is a relative path inside the storyboard folder (no `..`, `~`, absolute path or symlink out) |
| input-kind, unknown-input | inputs are `text` or `image`; a shot names only image inputs that exist |
| model, params, aspect | the frame and clip models are in the CLI table for their kind; params are the model's own; 9:16 throughout |
| caption-block | the block is one of `hook-title`, `lower-third`, `quote-card`, `end-question`; the caption and vars fit its `params.schema.json` |
| duplicate-id | shot and input ids are unique |

## The Higgsfield CLI table

`higgsfield-cli.json` holds the model ids and every argument form as data. The two model ids
(`mock_frame_v1`, `mock_i2v_v1`) are invented and marked `mock`; the live client refuses them. The argument forms
are **not checked against Higgsfield CLI 1.2.2** (`checked_against_cli: null`): the live run (a separate, spend-gated
part of ZAB-12) checks them first, then sets the real model ids and `checked_against_cli`.

## Before the live half (open review findings)

As shipped, no live spend is possible: the table holds only `mock` models and the live client refuses them. The first
real model id in the table makes the points below live, so settle them in the same change (a test fails when a
non-mock model id appears in the shipped table, to force that read):

- **One reservation per job, across plan folders.** The create lock is per folder; two folders for the same storyboard
  can each adopt a reservation and call create. Make the reservation and the lock global per job key.
- **Approval binds the exact generation.** The receipt covers the digest of model, every parameter, the prompt and each
  reference image's content hash; a change after approval invalidates it.
- **The gate sits in the client.** `CliClient.create` takes the reservation and receipt itself, and the mock flag comes
  from the client, not from the caller.
- **Destination checks run at run time**, on the final path (not only at plan time, not only the parent): not inside
  git, `07-outputs`, `assets/generated` or a symlink, also after a plan folder was moved.
- **Provider answers are checked:** the status record names the job, model and prompt; the download is the expected
  type and size; the host is an allowed one, with no cross-host redirect.
- Smaller: a failed re-probe must not keep the old credit figure; the cost call passes images when a model needs them;
  durations above 15 s are refused; the exit-1 sentence above must not promise "nothing was created"; log job ids on the
  Plane ticket when the first live job exists.

## Rights

Every asset line in `rights.json` and the manifest carries inputs, source, licence and the Higgsfield job id once
it exists. The fixture is an invented ad for an invented scene: no person, no product UI, no music, no voice, no
third-party file. Its media bytes are made at test time and never committed.

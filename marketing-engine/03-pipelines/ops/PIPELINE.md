# ops

The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
writes `runs` rows and posts one line to #agent-alerts when a step fails.

## Commands

    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    bin/engine ops uninstall [job ...]
    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts

## Jobs

| job | schedule | catch-up | steps |
|---|---|---|---|
| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card`, only when the slot date has a row in the content calendar (otherwise a quiet run, no model, no alert) |
| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --day {day}` once per new footage day that has no cut version (new files in a day with a version are logged `no_new_day`; a change goes through `cut revise`) |
| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
| measure | daily 21:00 | 24 h | `measure run --due` |
| intel | Sunday 18:00 | 36 h | `intel run` |
| week | Monday 07:00 | 48 h | `learn build`, `plan week --from {slot}`, `script week --from {slot}` |
| aeo | Wednesday 07:00 | 48 h | `aeo track --record` |
| digest | Friday 15:00 | 48 h | `digest build --post` |
| verify | daily 23:00 | 24 h | `verify --all` |

## Steps (one run of a job)

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |

## Rules

- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
  A repeat trigger exits 0 and repeats nothing.
- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
  A slot older than the job's catch-up window is closed unrun (`expired`).
- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
  it posts a `[drill]` alert and never moves the watermark.
- Interval jobs get one calendar trigger per slot (31 for inbox), so a sleep never skips the schedule.
- Every trigger first reconciles: a `start` row with no `end` (a crash) is closed as `interrupted` and the slot reruns.
- Resume: each finished step writes a `step_done` row with its input hash; a rerun of the same slot skips the steps already
  done and starts at the first unfinished one. A changed input (for example a new inbox hash) reruns that step.
- Each step runs in its own process group; on timeout or stop the whole group is killed, so no grandchild survives.
- Alerts, plist calls and children all use `envsafe.tool_env()`. The aeo job runs `aeo track --record`; the digest job runs
  `digest build --post`.
- The child runs with `envsafe.tool_env()`: no billing key, no credential-looking variable.
- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
- The plists name the engine root they were installed from. After a merge, run `bin/engine ops install`
  from the main checkout.

## Done check

`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
run exits 0 without new rows; `bin/engine ops run week --force-fail` posts one `[drill]` line with a log path.

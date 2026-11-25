# MausBot routines for the marketing loop

These files register the weekly loop from the 2026-11-19 audit (action 6) as MausBot routines. All times are America/Los_Angeles.

| Routine | Bot | When | Runs |
|---|---|---|---|
| ZAB · Sunday intel refresh | Intel Scout | Sun 18:00 | `ops run intel`, then up to five ideas to the Chief |
| ZAB · Monday review and plan | Marketing Chief | Mon 06:00 | `ops run week --slot <today>`, then Analyst review and Scriptwriter lint |
| ZAB · Daily brief | Marketing Chief | daily 06:30 | `ops run brief` (the job posts its own #agent-inbox card) |
| ZAB · AEO check | Writer | Wed 07:00 | `ops run aeo`, then a comparison from the Analyst |
| ZAB · Weekly digest | Marketing Chief | Fri 15:00 | `ops run digest` (the job posts its own #agent-inbox card) |
| ZAB · Day-end report | Marketing Chief | daily 21:30 | read only: ops status, measure status, ops readback; posts to #agent-inbox through the bridge |
| ZAB · Metric capture | Analyst | no schedule (off) | started only by the due-check (re-asks an open window every 3 h); runs `measure run --due --notify` |

**Metric due-check.** `metric_due_check.py` runs every 30 minutes from launchd (`com.zs.zab.mausbot.metric-due`). It is
plain code. When no window is due it prints `quiet` and makes no network call and no model call. When a window is due,
it starts *ZAB · Metric capture* one time for each (post, window). It keeps state in `~/.local/state/zs-agent-business/mausbot/metric-due.json`.

**No duplicate runs.** A routine runs `engine_job.py start <job>`. That starts `bin/engine ops run <job>`, the same command the
launchd timer `com.zs.zab.engine.<job>` runs. They share one flock and one slot watermark, so a slot runs once:
- If one of them already holds the lock, the other one prints `busy`.
- If one of them already finished the slot, the other one prints `idle`.

The timers stay as a fallback. `03-pipelines/ops/jobs.py` `OWNERSHIP` records which one leads each job.
Remove a superseded timer only after a clean week of routine runs.

**Long jobs.** A bot's shell call cannot wait hours, so the routine first runs `engine_job.py start <job>`. It then runs
`engine_job.py wait <job>` again and again. Exit codes: 0 ok, 1 failed, 4 still running.

```sh
python3 09-mausbot/routines/register.py            # create or update every routine from spec.json (idempotent)
python3 09-mausbot/routines/register.py --check     # exit 1 when MausBot differs from spec.json
python3 09-mausbot/routines/register.py --run "ZAB · Day-end report"
python3 09-mausbot/routines/metric_due_check.py check [--dry-run] | install | uninstall | status
python3 -m unittest 09-mausbot/routines/tests/test_routines.py 09-mausbot/slack-bridge/tests/test_bridge.py
```

Logs: `~/Library/Logs/zs-agent-business/mausbot/`.

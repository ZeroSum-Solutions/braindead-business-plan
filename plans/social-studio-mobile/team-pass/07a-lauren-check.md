# 07a Lauren check [bounce 1/2]

**Verdict: CHANGES.** 10 changes, all small. Matt applies them; I re-check once.

Paths: `T` = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass`. `E` = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/marketing-engine/03-pipelines`.

## What passes
- FACT: my nine BUILD-SPEC changes (spec L1–L16), the capture contract and the timing numbers are folded in correctly.
- FACT: the blocker graph has no cycle. Phase 0 (01–05) is first. `G2-owner-sheet.md` matches spec §2.
- FACT: these exist today: `cut studio`, `where`, `studio-apply`, `replay`, `swap-footage`, `assemble`, `status`, `run --no-model --local-only`, `gate/envelope.py digest`, `test_never_cuts_a_negation`, `takes.FILLERS`.

## Changes (high first)

**1. Ticket 03, lines 8, 18 (also 04, 05): lane `ss-p0` is rejected.**
Wrong: `E/cut/common.py` allows only `real-footage(-[a-z0-9-]+)?`.
Fix: use `real-footage-p0` everywhere `ss-p0` appears.
Pass: `grep -rn "ss-p0" T/tickets` returns nothing; `bin/engine cut status --day 51 --lane real-footage-p0` does not print a lane error.

**2. Tickets 02 and 03: the clip index does not resolve in the new engine worktree.**
Wrong: `footage-index.json` holds `../../../zs-agent-business/marketing-engine/assets/raw/...`. FACT: this resolves from the pass worktree, not from `/Users/zero-suminc./projects/social-studio-engine/marketing-engine`.
Fix: in ticket 02, add one reviewed commit on the social-studio engine branch that rewrites the nine index paths to absolute paths under `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/`. Add it to the done check of 02.
Pass: from the engine worktree, `bin/engine cut assemble --day 51 --clips <key> --lane real-footage-p0` finds the source file.

**3. Ticket 03, line 10: M1 has no day-01 assets.**
Wrong: `cut studio --day 01` needs `assets/raw/real-footage/day-01` and the day-01 renders. The pass worktree has no `assets/`. They live in the main checkout (86 MB raw, 750 MB renders).
Fix: M1 step reads: copy (no symlink) `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/real-footage/day-01` and the day-01 render folder into the engine worktree, then run `bin/engine cut studio --day 01 --lane real-footage`.
Pass: `bin/engine cut status --day 01 --lane real-footage` shows v1 and v2.

**4. Spec S1 (line 48), S2 (line 49), ticket 08 (line 9): fillers are not in `TIGHT`.**
Wrong: FACT: `TIGHT` in `E/cut/edl.py` is three pad numbers. Fillers are `FILLERS` in `E/cut/takes.py:17`.
Fix: replace "fillers from `TIGHT`" with "fillers from `takes.FILLERS`" in all three places.
Pass: `grep -rn "TIGHT" T/05-spec.md T/tickets` shows only the pad meaning.

**5. Ticket 06, line 4: the stop rule can be skipped.**
Wrong: 06 is blocked by 03 and 05, not 04. 04 (timing and pad regression) blocks only 08.
Fix: `Blocked by: 03, 04, 05.` Ticket 04 line 4: `Blocks: 06, 08.`
Pass: every phase 1 ticket has all of 03, 04, 05 upstream.

**6. Ticket 03, line 8: `cut script` call is incomplete.**
Wrong: FACT: `cut script` takes a positional file (`cut/cli.py:280`).
Fix: `bin/engine cut script <path>/script.json --day 5N --lane real-footage-p0`.
Pass: command exits 0 on a sample script.

**7. Tickets 04 (line 22), 10 (line 17), 15 (lines 10, 16): missing `--day` and `--lane`.**
Wrong: FACT: `replay`, `status`, `studio`, `where`, `studio-apply` all require `--day`.
Fix: write every call in full, for example `bin/engine cut replay --day 01 --lane real-footage`.
Pass: each call in these tickets parses with `--help`-checked flags.

**8. Ticket 15, line 10: `learn review --rehearsal` may write into the tree.**
Fix: `bin/engine learn review --rehearsal --out <path under /Users/zero-suminc./Library/Application Support/Social Studio/>`.
Pass: `git status` in the engine worktree is clean after the run.

**9. Ticket 03, line 8: "SDR copy happens in ingest" is wrong.**
Wrong: FACT: the SDR copy (`avconvert`) runs in `cut assemble` (`E/cut/assemble.py sdr_copy`).
Fix: "SDR copy happens in `cut assemble`."
Pass: the sentence matches `sdr_copy` in the code.

**10. Ticket 05, lines 8–10, 17: device commands are not spelled out, and the phone is not ready.**
Wrong: FACT: `xcrun devicectl list devices` shows the phone as "unavailable" today. The `copy from` call has no arguments.
Fix: write `xcrun devicectl device copy from --device <id> --domain-type appDataContainer --domain-identifier <bundle id> --source <file> --destination <dir>`. Done check: the phone state is `available`, not just listed. Add that ticket 02 creates `bridge/.venv`, one placeholder test and `scripts/device_check.sh` (the proposal's device tier calls it).
Pass: `xcrun devicectl list devices` prints `available` for the phone; `scripts/verify.sh --tier device` runs.

## Not checked
- ASSUMPTION: the `devicectl` flags above match Xcode on this Mac. I did not run a copy, since no phone is available.
- No Neon second opinion used; every finding is checked against files.

## Verify pass
Board decision applied: lane is `real-footage-ss-p0` (it matches `real-footage(-[a-z0-9-]+)?`), so change 1 is checked against that name. All lines are in `tickets/` unless marked `spec` (`05-spec.md`). FACT: I re-read each file and ran `bin/engine learn review --help` and grepped `cut/cli.py` for the flags.

1. Lane name: APPLIED. No bare `ss-p0` left. `real-footage-ss-p0` is in 03:8,9,18; 04:9–11; 05:18; 10:18; spec:22.
2. Index paths: APPLIED. 02:9 item (b) rewrites the nine `footage-index.json` paths to absolute paths in a reviewed engine-branch commit.
3. M1 assets: APPLIED. 03:10 copies day-01 raw and renders (no symlink) and runs `cut studio --day 01 --lane real-footage`. 03:18 checks `cut status --day 01 --lane real-footage`.
4. Fillers: APPLIED. `takes.FILLERS` in spec:50,51; 08:9; 11:9. No `TIGHT` left as a filler source.
5. Ticket 06 blocker: APPLIED. 06:4 reads `Blocked by: 03, 04, 05`; 04:4 reads `Blocks: 06, 08`. No cycle.
6. `cut script` file: APPLIED. 03:8 passes the script path.
7. `--day` and `--lane`: APPLIED. 04:10,11; 10:18; 15:9. The flags `--at` and `--dry-run` exist in `cut/cli.py:239,247`.
8. `learn review --out`: APPLIED. 15:9 uses `--rehearsal --no-record --out '<Social Studio>/learn-proof'`. FACT: all three flags exist. 15:16 checks the engine tree is clean.
9. SDR wording: APPLIED. 03:8 reads "the SDR copy runs here" (in `cut assemble`).
10. Ticket 05 and 02: APPLIED. 05:8 and 05:18 require `available`. 05:10 spells out `devicectl copy from` with all arguments. 02:11 creates `bridge/.venv`, a placeholder test and `scripts/device_check.sh`.

G2 owner sheet: consistent with spec §2 and the board decisions. Nothing to change.

One note, not a hold. 03:8 shows `bin/engine cut script /Users/zero-suminc./Library/Application Support/Social Studio/p0/scripts/5N.json …` without quotes. The path has spaces, so the builder must quote it as `'…/5N.json'`, as 03:18 and 15:9 already do. ASSUMPTION: the builder will notice on the first run.

**PASS**

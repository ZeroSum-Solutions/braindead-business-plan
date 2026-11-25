# judge

The blind judge panel, per-type calibration, the modality probe and the model routing check (SPEC 6.3 and 3.2).
A judge scores an item it cannot attribute: no model, prompt or QC name reaches it, the A/B order differs per
judge, and the key that maps labels back to roles stays sealed until every verdict is locked.

## Commands

    bin/engine judge probe [--judge J] [--modality text|frames|video]   # real attempts; writes 04-agents/judges/modality.json
    bin/engine judge calibrate <type>|--all [--judge J] [--repeat 3]       # 3 anchors vs 3 slop controls, 3 runs; drops invalid judges
    bin/engine judge matched --type T --brief FILE --out DIR             # a matched comparison and 3 matched slop controls
    bin/engine judge pack ...                                            # build a blind pack (no model call)
    bin/engine judge run <pack> [--judge J]                              # run every judge that has not locked
    bin/engine judge lock <pack> --judge J --ballot FILE                 # lock an attended judge's ballot
    bin/engine judge key <pack>                                          # refused until every verdict is locked
    bin/engine judge check <pack> [--candidate FILE] [--json]            # the pass rule from bytes; exit 0 only on a pass
    bin/engine judge asset ... --source-url U --rights R [--example ID]  # matched items, pack, panel and check in one call
    bin/engine judge lint <path> [--redact]                              # model, vendor and prompt names
    bin/engine judge status [--json]                                     # probe, calibration and routing in one table
    bin/engine judge routing [--write] [--json]                          # check 04-agents/routing.json; --write renders ROUTING.md
    bin/engine judge summary [--json]                                    # blind/calibration.json + blind/summary.json from the packs on disk

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 probe | `engine judge probe` | a fresh random code word per modality | `04-agents/judges/modality.json`, `08-audit/judge-runs/probe-*/probe.json` | judge | none |
| 2 calibrate | `engine judge calibrate` | `04-agents/judges/<type>/anchors.json`, `anchors-private/` (git-ignored), `slop/` | `04-agents/judges/<type>/calibration.json`, `08-audit/judge-runs/dropped.jsonl` | judge | none |
| 3 match | `engine judge matched` | the brief the candidate answers | comparison and three slop controls | judge | none |
| 4 pack | `engine judge pack` | candidate, comparison, slops | blind pack, hash-chained ledger, sealed key, escrow secret (git-ignored) | judge | none |
| 5 score | `engine judge run` | one folder per judge, scale and rubric | locked ballots with six scores and a cite each | judge | none |
| 6 open | `engine judge key` | all ballots locked | `sealed/key.opened.json`, `open` ledger row | judge | none |
| 7 check | `engine judge check` | pack, optional shipped asset | pass or the failures list | judge | none |

## Rules

- Pass rule: each active judge mean 4.4 or more; every dimension 4 or more; at least three families; the candidate
  strictly beats the comparison and all three slop controls and ranks first. A tie, a missing score or a missing
  ballot fails.
- A judge counts for a type only after it ranks all three anchors above all three slop controls in that type's
  calibration. An invalid judge is dropped and logged. A type needs three active families.
- Anchors are third-party work kept as URL plus our notes. Captured copies live in `anchors-private/` and never leave
  the machine. Internal study only.
- A judge is active only after its last three calibration runs under its current backend, model and family were all
  valid (`04-agents/judges/<type>/calibration-history.jsonl`). A failed run stays in that window. Change a judge's
  model in `judges.json` and it is inactive until it passes three runs again; a probe made with another model is void.
- The sealed key holds the roster, the labels, the item hashes and the hash of every judge folder. `key` and `check`
  read only the sealed copy, and release it only after every sealed-roster judge has a lock row with a valid MAC, a
  ballot file that matches the lock and a folder that matches the sealed hash. `pack.json` is public and untrusted.
- Role-named copies of the items live in the git-ignored escrow (`08-audit/judge-runs/.escrow/<pack>.stage`), never
  in the pack. Calibration pack `judges/` and `ballots/` are git-ignored (they hold private anchors).
- A ballot cites positions that exist: an integer line or an exact 10+ character quote (text), an in-range frame or a
  time (frames), seconds inside the clip (video), a region word for a single still. Each item also needs
  `last_third_at`, a position in the last third, plus a sentence about it. `null`, booleans and numbers as notes fail.
- A video item needs sampled frames (6 or more, first at 1 s or less, no gap over 8 s) or a 3-180 s clip with audio,
  and a transcript of 12 words or more; a candidate or comparison needs a timed `.vtt` that reaches the last frame.
- Judge CLIs run under `sandbox-exec` with the engine tree (packs, keys, escrow, anchors) unreadable and unwritable,
  no MCP servers, no skills, and read-only tools (`ZS_JUDGE_SANDBOX=0` off). Not blocked: the network, and other
  repos on the machine. A judge folder is copied to a temp directory before each call.
- `summary` re-runs the pass check on every pack and sets `i2_all_types_pass` only when the latest revision of every
  example in `04-agents/judges/required-examples.json` passes and no judged example of a type is failing.
- A judge that refused a modality in the probe never scores it. Video clips go to a refusing judge as frames plus
  transcript.
- Every model call goes through `_lib.models.call_model` (host allow-list, banned model ids, run log).

## Done check

`bin/engine test` passes the judge tests, `bin/engine judge routing` exits 0, `bin/engine judge status` shows at
least three active families for every type judged.

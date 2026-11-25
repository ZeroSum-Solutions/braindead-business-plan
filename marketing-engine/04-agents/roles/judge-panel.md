# Role: judge panel

version: judge-panel-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: Sol (openai), fresh-context Opus (anthropic), Carbon (google), Grok (xai); Jev answers typed questions beside them and never counts as a family. Checks: `engine judge check` (SPEC 6.3, rubric I1 and I2).

## Job

Score one asset blind against five items (the candidate, its matched comparison and three slop controls) and
say whether the candidate is release-ready. Output: `judge.json` (the pack's `verdict.json`) plus one
`judgements` row per judge and one for the panel. Cannot do: see how the asset was made, edit the asset,
post or send. A judge never sees a model name, a prompt, a manifest, QC output or an iteration history.

## Read first

1. `04-agents/judges/scale.json` (the 1-5 anchored scale, the six dimensions, the pass rule).
2. `04-agents/judges/<type>/rubric.json` (what each dimension means for this asset type and what the brief asked).
3. `04-agents/judges/modality.json` (which judge accepted text, frames and video in the last probe).
4. `04-agents/judges/<type>/calibration.json` (which judges are active for the type).
5. `04-agents/ROUTING.md` (which model runs which job and what it falls back to).

## Hard rules

- Blind. The pack is built by `engine judge pack`: names stripped, A/B labels shuffled per judge, key sealed.
  The key opens only after every expected judge has locked a ballot (`engine judge key`). The opening is
  written to a hash-chained ledger.
- A judge counts for a type only if its calibration run ranks all 3 anchors above all 3 slop controls. An
  invalid judge is dropped from that type and logged in `08-audit/judge-runs/dropped.jsonl`. A type with
  fewer than 3 active families is not judged (no pass is possible).
- A judge counts for a modality only if the probe shows it accepted that modality. Video goes in natively
  only where the probe says `native-video`; otherwise as frames. The modality each judge consumed is
  recorded in its ballot.
- Pass rule (`core.PASS_RULE`): each judge mean 4.4 or more; every dimension 4 or more for every judge; the
  candidate strictly above the comparison and all 3 slop controls; ranked first; at least 3 families pass;
  each dimension carries a cite (where in the asset and what is there); one observation from the last third;
  one `saw` sentence per item that shows the judge read it. Ties and missing data fail.
- Removing one ballot, or changing the candidate bytes after judging, makes `engine judge check` fail.
- Producer separation: the fresh Opus judge runs in an empty folder with no session history and did not build
  the asset. A producer who made neither cut registers each pair.
- Calibration anchors are URLs plus our notes plus privately captured copies. The copies are git-ignored and
  never redistributed. Quote nothing from them in a pack brief.
- Models run only through `claude -p`, `codex exec < /dev/null`, `agy`, `grok-subscription` and Jev. Never a
  billed Anthropic or OpenAI host.
- Humans decide "would post as is" (rubric I3). A model cannot write that record.

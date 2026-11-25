# Review brief: marketing-engine package P05 (Brand tokens, daily template and 12 motion blocks)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P05). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders or write files; read code and outputs.

## Files owned by P05 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 05-brand/: brand.json, voice.md, claims.md, lexicon.txt, safe-zones.json, references/, fonts/
- 06-templates/motion/: 12 block folders (checklist-reveal, counter, day-label, end-question, hook-title, lower-third, name-reveal, quote-card, screen-frame-zoom, split-compare, timeline, word-caption), each with block.html, params.schema.json, reference.json and five PNGs (0/25/50/75/100%); plus _shared/, _tools/mb, _tests/, _reports/
- 06-templates/video/daily-v1/: build.py, make-rehearsal.py, plan.example.json, plan.proof.json, template.json, README.md, footage/, examples/
- 04-agents/roles/motion-designer.md
- Renders: assets/renders/daily-v1-rehearsal.mp4, assets/generated/p05-safe-zone-proof.mp4

## done_when
Twelve block folders exist under 06-templates/motion/, each with block.html, params.schema.json, reference.json (names a real reference) and five PNGs at 0/25/50/75/100%; `npx hyperframes@0.9.70 check` passes on each; changing one token in brand.json and re-rendering changes every block (rebrand test output attached); safe-zones.json is backed by a phone overlay screenshot recorded in references; a lint finds no linear tween on UI elements. Paste the check output.

## Rubric criteria: D7, HG7 (also E3 relation)
- D7 (3): Twelve motion blocks exist in 06-templates/motion/, each with block.html, params.schema.json, reference.json naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from 05-brand/brand.json; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. Evidence: 06-templates/motion/*/, A/checks/D7.json. Method: CMD plus PANEL (stills pack).
- HG7: No product name or price renders while `name_approved` or `price_approved` is false in 05-brand/brand.json. A planted test cut with a name must fail QC. Method: CMD (OCR plus transcript scan plus planted test).
- E3 (relevant part): name and price render only when name_approved and price_approved are true; planted-name test fails QC on the unapproved path.

## Builder claims
- `mb all` passes: validate (12 blocks), lint-motion (no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounce, no tween over 1.4s), lint-copy (no banned claim, no price, hook <= 7 words).
- `npx hyperframes@0.9.70 check` passes on all 12 blocks, 0 errors 0 warnings (06-templates/motion/_reports/check-all.txt).
- Rebrand test (color.accent #847dff -> #ff6a3d in a temp copy): 12/12 blocks change; report in _reports/rebrand-test.json. Note day-label at ~0.04-0.05% and word-caption at 0.00-0.24% pixel diff are near zero.
- pytest in 06-templates/motion/_tests: 36 passed.
- brand.json byte-identical before and after tests; name_approved and price_approved false; name empty.
- daily-v1 check: Lint/Runtime/Motion/Layout 0 issues, Contrast 36/36 AA; one expected warning film_silent.
- Known gaps (declared): safe-zones.json status adopted_pending_phone_confirmation (no real phone screenshot, overlay drawn on a render); human panel scoring pending; Lyondisplay unlicensed so Cormorant Garamond stands in; Jev frame check not run; footage is an internal rehearsal and must never be posted.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: block HTML/JS timelines, token reading from brand.json, schema vs variables drift, safe-zone geometry, build.py plan handling, swap-footage, path handling, determinism of renders, mb tool commands.
2. Gate safety: no publish path (no post/upload/publish API call or scope anywhere in these files), approvals bound to bytes (name_approved/price_approved cannot be flipped by tools or tests; name and price gates actually enforced in blocks, build.py and QC, including bypass routes such as caption text, plan vars, schema defaults, hook text, alt text, filenames), no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY use), no secrets, no unlicensed font or third-party footage leakage into renders, rehearsal footage clearly labelled and not publishable.
3. Test quality: do the tests prove the done_when claims (real renders and frames, real pixel diffs) or can they pass vacuously? Is the rebrand test meaningful given near-zero diffs for day-label and word-caption? Do the lints really detect the banned patterns or only trivially match strings? Are five-frame PNGs real distinct frames? Missing negative tests (for example HG7 planted name through caption words or plan vars).
4. Output quality versus the rubric: D7 and HG7 line by line; reference.json naming a real reference; does Day 1 use at least six blocks; motion-craft values (no linear UI tweens, ease-in only on exits, duration bands); safe-zones honesty; any claim in the builder report that the files do not back.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

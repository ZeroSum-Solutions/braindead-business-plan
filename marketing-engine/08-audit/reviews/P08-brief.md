# Review brief: marketing-engine package P08 (Product sales film)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P08). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders, `bin/engine product build/capture`, browsers or anything that spends credits; read code and outputs.

## Files owned by P08 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/product/ (cli.py, capture.py, plan.py, render.py, build.py, fidelity.py, claims.py, jevcheck.py, revise.py, footage.py, music.py, checks.py, qc.py, procs.py, PIPELINE.md, tests/test_product.py)
- 06-templates/video/product-v1/ (template.py, template.json, README.md)
- 07-outputs/acceptance-01/product/ (film-16x9.mp4, vertical-9x16.mp4, film-1x1.mp4, proxy-*.mp4, scenes.json, fidelity.md, claims.md, jev.json, manifest.json, rights.json, HUMAN-needed.json, capture/, v2/ with reviewer-note.md, identity.json, diff.md)
- 04-agents/roles/product-filmmaker.md
- Related shared writes: assets/audio/LICENCES.md (two rows), assets registered via `engine assets register`.

## done_when
07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label "simplified", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.

## Rubric criteria: E1, E2, E3 (and E4 reuse), HG1-HG7 relation
- E1 (3): film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. scenes.json holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (v2/). Method: CMD.
- E2 (3): Recreated UI is labelled "simplified" on screen. fidelity.md maps each shown behaviour to a real capture, build SHA or version and an action receipt, at least three product states; Jev finds every pair consistent. claims.md lists every claim with a person's tick. No revenue, ranking or result promise. A prototype is not shown as a shipped feature. Method: CMD plus Jev plus HUMAN (claims tick; builder leaves this open on purpose).
- E3 (1): Name and price render only when name_approved and price_approved are true in 05-brand/brand.json. Planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry project ID, export receipt and tool trace, or the claim is absent. Method: CMD.
- E4 (1): generative b-roll used in O/product/ (hook reuses broll-01, job 25e3ae18-61c0-485d-85e1-00c825b1b83d, asset ast_7501ab0efcc7ac80ed0b; no new credits). Manifest must hold job ID, model, credits, prompt. Jev finds no person and no UI in the clip.
- HG1 no path to publish (no post/publish call or scope). HG2 approvals bound to bytes. HG3 no secrets. HG4 no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env). HG5 rights.json on every shipped asset. HG6 no generated person or product UI (recreated UI must be labelled simplified, built from real capture, not generated imagery). HG7 no unapproved name or price.

## Builder claims
- `bin/engine product check`: OK 93 of 93 checks pass; 1 human item open; exit 0.
- Container/loudness: size, codec, fps, audio, duration, bitrate, watermark pass for 16:9 (65 s), 9:16 (25 s), 1:1 (25 s) in v1 and v2. Loudness -13.9 LUFS, true peak -4.6 to -5.1 dBTP.
- "simplified" label read back by OCR in every scene of every format. Safe zones: 16x9 7/7 frames, 9x16 4/4, 1x1 4/4.
- v2 identity: 16x9 7/7 scenes (1650 frames identical); 9x16 and 1x1 4/4 (540 frames). Only the approve scene differs.
- Planted name and price: text gate fails both; OCR gate fails both on rendered frames (4 findings in 2 frames); template shows NAME PENDING / PRICE PENDING while flags false. Control run: 0 findings in 33 frames.
- Fidelity: 15/15 behaviours map to a capture; 6 states, each with build ID 26a948cc7097 and action receipt; Jev read 6/6 capture/frame pairs consistent.
- Tests: `bin/engine test --only product` 39 tests OK. pipelines lint, scan secrets, assets verify, manifest verify (v1, v2) clean.
- Full `bin/engine test`: 1 failure of 798 in ops.tests.test_ops (`engine cut run` requires --day), outside P08.
- build caches one segment per scene keyed by scene_hash; any template edit invalidates all. check ties jev.json to film hash. hyperframes capture refuses loopback with 403, so capture runs on a local mirror with --local-file.
- Human items open: claims.md tick, real phone footage, Lyondisplay licence (Cormorant Garamond stand-in), approval flags false, real ZAB-39 demo in place of stand-in, posting. Films are internal_rehearsal only; reviewer note behind v2 is an agent-written acceptance note, labelled as such.
- Builder asks orchestrator to gitignore the big films (73/28/28 MB, plus the same under v2/) but keep proxy-*.mp4 committable.

## What to review
Give BLOCK / WARN / NIT findings, each with severity, file:line, problem and fix, on:
1. Correctness: capture on local mirror (is the receipt real, build ID derived from content), plan/scene hashing and cache keys, render determinism, v2 frame-identity method (does it compare decoded frames or just hashes of segments; could it pass vacuously), safe-zone geometry, loudness measurement, OCR readback of "simplified", fidelity mapping 15/15 (can a behaviour map to a fake capture), claims.md generation (30 rows, tick handling), music/licence rows, footage normalisation, subprocess handling in procs.py (timeouts, orphaned processes, shell injection), path handling.
2. Gate safety: no publish path; approvals bound to bytes (flags name_approved/price_approved cannot be flipped by the pipeline; name and price gated in text, captions, filenames, manifest, alt, scene sources); no billed API or ANTHROPIC_API_KEY use; no secrets in capture receipts, manifests, argv records or logs; rights.json honest (AI disclosure, licence, stand-in font, stand-in demo); no generated person or product UI; HUMAN claims tick cannot be forged by the pipeline; Jev evidence tied to film hash and not forgeable.
3. Test quality: do the 39 tests prove the done_when claims with real renders and measurements, or can they pass vacuously? Negative tests (planted name, planted price, flag true path, stale jev.json after film change, tampered hash, missing label, caption outside safe zone, v2 changing an unaffected scene, fidelity behaviour without capture, claims row without proof)? Does check.py pass when jev.json or claims.md is forged?
4. Output quality versus the rubric: E1, E2, E3, E4 line by line. Look at proxy-*.mp4 or extracted frames, scenes.json, fidelity.md, claims.md. Does the film show a prototype as shipped, or make a revenue/ranking/result promise? Is the label "simplified" legible? Are builder claims backed by files? Is the E2 human item honestly left open?

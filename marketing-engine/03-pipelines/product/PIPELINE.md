# product

The product sales film (P08, ZAB-68). Path A: the real pilot dashboard is driven and captured, then recreated as HTML in
our brand tokens (labelled "simplified recreation") and rendered as a 65 s 16:9 film, a 25 s 9:16 cutdown and a 25 s
1:1 square. Path B: real phone footage goes behind the hook with one command. The engine never posts and never sends:
a person ticks `claims.md`, approves the name and the price, and posts by hand (BRIEF rule 6).

## Commands

    bin/engine product capture               drive the dashboard (agent-browser), screenshot + receipt each state, run `hyperframes capture`
    bin/engine product build [--force]       gate the plan, render 3 formats from cached per-scene segments, write scenes.json, fidelity.md, claims.md, manifest
    bin/engine product jev                   Jev judges each capture against the rendered frame of its scene (12 calls)
    bin/engine product claimcheck [--version v1|v2]   Sol (GPT-6.1 Sol) and Jev each judge every claim of claims.md against its evidence; a planted false claim (X99) must be rejected by both
    bin/engine product revise [--note F]     apply a reviewer note to one scene; build v2/ with every other scene frame-identical
    bin/engine product swap-footage CLIP [--kind phone|screen_recording|internal_rehearsal]   Path B, one command, rebuilds
    bin/engine product check [--skip-planted] [--no-jev] [--json]   the acceptance gates; exit 1 names the check that failed

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 capture | `product/capture.py` over `agent-browser` (session `zab68-product-capture`) | the pilot dashboard build (`127.0.0.1:3231`) | `capture/shots`, `capture/dom`, `receipts.json` R01-R07 (state, action, build ID, hashes) | engine | none |
| 2 design extract | `npx hyperframes@0.9.70 capture --local-file` on a mirror of the served page | the mirrored page (`capture` refuses a loopback URL with 403) | `capture/hyperframes-capture.json`, tokens, screenshots | engine | none |
| 3 plan | `product/plan.py` | `FILM` and `CUT` scene tables, `footage.json` if swapped | `scenes.json` plan, validated: whole frames, 45-75 s / 15-30 s, hook 7 words or fewer | engine | none |
| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
| 5 render | `product/render.py`, `06-templates/video/product-v1/template.py`, HyperFrames 0.9.70 | one HyperFrames project per scene, broll-01 or swapped footage | cached CBR segment per scene keyed by `scene_hash` | engine | none |
| 6 music | `product/music.py` | the score table in the file | `assets/audio/product-bed-<N>s.m4a`, -14 LUFS, row in `assets/audio/LICENCES.md` | engine | none |
| 7 join | `product/render.py join` | segments, bed | `film-16x9.mp4`, `vertical-9x16.mp4`, `film-1x1.mp4` (stream copy, closed GOPs), `proxy-*.mp4` | engine | none |
| 8 fidelity | `product/fidelity.py` | `receipts.json`, captured DOM text, dashboard source | `fidelity.md`: 6 states, 15 behaviours, each mapped to a capture, build ID and receipt | engine | none |
| 9 Jev | `product/jevcheck.py` over `stills/jevlib` (`jev-decide`) | capture screenshot, rendered frame per state | `jev.json`, `jev-frames/`; every pair consistent or the check fails | engine (Jev) | none |
| 10 claims | `product/claims.py` | scene claim ids, `05-brand/claims.md` | `claims.md`: every on-screen line mapped to a claim and its proof | engine | a person ticks (reviewed by, date) |
| 10b claim check | `product/claimcheck.py` (one Sol call, one Jev call per claim) | `claims.md` rows with the on-screen lines, the behaviours and receipts they rest on | `claimcheck.json`: every claim `supported` by Sol and p >= 0.5 by Jev, the control `unsupported` and p < 0.5; `validate` recomputes both prompts from the shipped files and needs both calls in `data/runs.jsonl` | engine (Sol, Jev) | none (the tick stays a person's) |
| 11 revise | `product/revise.py` | v1 `scenes.json`, a reviewer note with a json changes block | `v2/` (3 films, proxies, `identity.json`, `diff.md`) | engine | the note comes from a person |
| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
| 13 package | `product/build.py write_manifest` | everything above | `manifest.json`, `rights.json`, `HUMAN-needed.json` | engine | a person closes each HUMAN item |

## Gates

- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.
- Label: every scene carries "SIMPLIFIED RECREATION / PILOT BUILD / INVENTED BUSINESS"; `check` reads it back by OCR.
- v2 identity: ffmpeg `framemd5` per scene interval; only the changed scene may differ.
- Footage kind `internal_rehearsal` never posts. Real people on camera need consent and a rights line first.

## Human items

`HUMAN-needed.json` lists them: the claims tick, phone footage, the Lyondisplay licence, the product name, the price,
and the real ZAB-39 demo. Everything up to each one is built and checked.

Order after any change to a film, a plan line or a claim: `engine product build`, `engine product revise`, `engine product jev` (it rewrites
`fidelity.md`, which holds the Jev probabilities), then `engine product claimcheck` (it binds the final `scenes.json` and `fidelity.md`), then
`engine product check`. Any new claims digest voids an earlier tick.

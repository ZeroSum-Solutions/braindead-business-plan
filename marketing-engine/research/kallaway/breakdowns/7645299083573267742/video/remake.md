---
videomd: 1
part: remake
tokens: 12913
---

## Remake plan

### Step by step

This is a talking head. Do the steps in this order; the detail for each is in the matching subsection below. 27% of the time is a motion-graphics explainer; its steps are included.

1. **Write the content**: write yours in the same 7 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 4 calls (9 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: where the original voice comes from is to confirm; record it yourself or use TTS; 16 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 58 shots at 1.2s each; 16 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Sound effects**: 5; place similar ones from a library at the times under “Sound”
11. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**7 3D render shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 20 shots → 1 scene, 6 camera setups; code render / screen capture 19 shots → 1 code project (9 parts); film / TV footage 12 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #8 | 5.7–6.6s | generate 4s, trim to 0.9s | reference images |
| G2 | #16–#18 | 16.5–19.9s | generate 4s, trim to 3.3s | reference images |
| G3 | #25 | 27.1–29.5s | generate 4s, trim to 2.4s | reference images |
| G4 | #48, #49 | 62.9–64.8s | generate 4s, trim to 1.8s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the styled text, text label, sticker on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (7)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #8 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_008_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot008.png` |
| #16 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_016_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot016.png` |
| #17 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_017_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot017.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #25 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_025_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot025.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #49 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #8 (locks Kane Kallaway look and outfit); `shots/shot_049_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot049.png` |

- **#8 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top half: OpenAI blog page "An OpenAI model has disproved a central conjecture in discrete geometry" (May 20, 2026, Research / Milestone). Bottom: Kane. The only on-screen proof of the claim
- **#16 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane
- **#17 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane
- **#25 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame terminal log text of a Go engine with a glowing mini grid overlay; round Kane overlay; caption "in a haystack"
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame 3D protein/molecule model in a viewer ("new materials"); round Kane overlay
- **#49 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #8's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-frame grey void with a small torus morphing into a coloured blob ("brand new physics"); round Kane overlay

**G1 · shots #8 · 0.9s**

- reference images: source frames of shots #8 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; soft frontal light, warm tones, background sharp.
[Shot 1] Top half: OpenAI blog page "An OpenAI model has disproved a central conjecture in discrete geometry" (May 20, 2026, Research / Milestone). Bottom: Kane. The only on-screen proof of the claim. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #16–#18 · 3.3s**

- reference images: source frames of shots #16, #17, #18 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; soft frontal light, warm tones, background sharp.
[Shot 1] Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:01.084, the camera cuts to: Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane. (composition: <Picture 2>)
[Shot 3] At 00:02.168, the camera cuts to: Top half: coloured Rubik's cube held by a robotic hand, rendered 3D, collage in 18 (OpenAI robot-hand style imagery) for "AI math models". Bottom: Kane. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #25 · 2.4s**

- reference images: source frames of shots #25 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; soft frontal light, warm tones, background sharp.
[Shot 1] Full-frame terminal log text of a Go engine with a glowing mini grid overlay; round Kane overlay; caption "in a haystack". (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #48, #49 · 1.8s**

- reference images: source frames of shots #48, #49 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; soft frontal light, warm tones, background sharp.
[Shot 1] Full-frame 3D protein/molecule model in a viewer ("new materials"); round Kane overlay. (composition: <Picture 1>)
[Shot 2] At 00:00.751, the camera cuts to: Full-frame grey void with a small torus morphing into a coloured blob ("brand new physics"); round Kane overlay. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**Prompt guides for MiniMax H3 / H3 Max**

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #3–#7, #9, #11–#13, #19, #20, #24, #26, #31, #32, #41, #45, #47, #50, #58 (24.44s on screen); Home studio, Window blinds, lit lamp, shelves, teal LED strip
- Lighting: night / low-light ambient, no dedicated fill, key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · pan / track/push-in: shots #20, #24, #47, 4.55s on screen, shoot about 10.5s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out: shots #3–#5, #11, 3.09s on screen, shoot about 11.1s
- Setup medium close-up · fixed camera (tripod / mount / on the desk) · push-in/static: shots #6, #9, #13, 3.63s on screen, shoot about 9.6s
- Setup close-up · moving camera (gimbal / handheld pan) · pull-out/push-in/static: shots #7, #12, #19, #26, #41, #45, #50, #58, 9.64s on screen, shoot about 25.6s
- Setup close-up · handheld · push-in: shots #32, 1.54s on screen, shoot about 3.5s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · push-in: shots #31, 2.0s on screen, shoot about 4.0s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1, #2 (0.0–1.2s)
- Part 2: shots #10 (8.5–9.2s)
- Part 3: shots #15 (14.3–16.5s)
- Part 4: shots #21–#23 (23.0–25.7s)
- Part 5: shots #33 (40.0–43.5s)
- Part 6: shots #36, #37 (46.3–51.2s)
- Part 7: shots #42–#44 (54.3–58.5s); #42, #43 use real screen recordings
- Part 8: shots #46 (58.9–62.1s); #46 use real screen recordings
- Part 9: shots #53–#57 (68.5–71.9s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–0.6s | vector shapes | Top half: gold dots on a black square lattice (unit-distance graph motif). Bottom: Kane on camera; first caption "OpenAI just" in orange serif with yellow outline. | pull out 8%/s, picture drifts right | ground #050608 · #1b191b #3a3533 #654b3e #847668 · drawn #9c795a #61463a #efdda0 #a2a19b | — |
| #2 | 0.6–1.2s | kinetic type | Top half: Islamic-star style dot-and-line lattice, headline bar types on. Bottom: Kane pointing one finger up, caption "just solved". | pull out 9%/s, picture drifts right | white, orange | most famous |
| #10 | 8.5–9.2s | kinetic type | Top half: animated dot-and-line diagram (point set with unit-distance edges) on black. Bottom: Kane. | pull out 12%/s, picture drifts right | white, orange | — |
| #15 | 14.3–16.5s | vector shapes | Top half: animated dot-and-line diagram (point set with unit-distance edges) on black. Bottom: Kane. | static frame, elements move inside it | ground #030406 · #1f1c1e #857c75 #3f3533 #5e5550 · drawn #8a7b71 #b07847 #60483c #e6e2c9 | — |
| #21 | 23.0–24.8s | vector shapes | Full-frame blue animated grid and chess pieces being "tested" one by one (search-tree visual); round Kane overlay; caption "AI is / testing them all". | static frame, elements move inside it | ground #002338 · #052c46 #143c58 #151313 #36586f · drawn #27566f #7e3729 #b3793c #859eb0 | — |
| #22 | 24.8–25.3s | vector shapes | Full-frame blue animated grid and chess pieces being "tested" one by one (search-tree visual); round Kane overlay; caption "AI is / testing them all". | static | ground #002338 · #07304c #042941 #295277 #161414 · drawn #1c5681 #97acbc #823426 #bb8138 | testing them all |
| #23 | 25.3–25.7s | vector shapes | Full-frame blue animated grid and chess pieces being "tested" one by one (search-tree visual); round Kane overlay; caption "AI is / testing them all". | static | ground #002338 · #0a3552 #1c5d96 #161414 #c7d3dc · drawn #0a609f #c9d6df #873b26 #968b75 | Eventually, |
| #33 | 40.0–43.5s | vector shapes | Top half: animated dot-and-line diagram (point set with unit-distance edges) on black. Bottom: Kane. | static frame, elements move inside it | ground #000002 · #0d0c10 #232022 #413936 #6a574c · drawn #94735c #5f473a #d0a45e #dadacb | — |
| #36 | 46.3–50.3s | vector shapes | Top half: animated dot-and-line diagram (point set with unit-distance edges) on black. Bottom: Kane. | pull out 2%/s, picture drifts down | ground #050608 · #18181b #474443 #2e2c2c #665b55 · drawn #867b74 #55473f #ae7645 #ccc9bd | — |
| #37 | 50.3–51.2s | vector shapes | Top half: animated dot-and-line diagram (point set with unit-distance edges) on black. Bottom: Kane. | pull out 1%/s | ground #020305 · #1b191c #59534f #3a302e #88796e · drawn #857870 #50433d #b17843 #d7d3be | of reasoning |
| #42 | 54.3–55.6s | data chart | Top half: first page of the paper "Planar Point Sets with Many Unit Distances" (abstract). Bottom: Kane. | picture drifts up | ground #fafafa · #0d0c10 #272224 #d7d7d7 #b1b1b1 · drawn #100d0f #a9a8a9 #292426 #717171 | Planar Point Sets with Many Unit Distances / OpenAI / I OpenAI / nar Point Sets with Many Unit Distan. / OjJenAI |
| #43 | 55.6–57.3s | data chart | Top half: zoom into the paper abstract. Bottom: Kane. Caption "AI's". | picture drifts up | ground #fafcfc · #0d0c10 #262226 #d9dcdb #886d5b · drawn #0f0d0f #fbfbfb #292528 | Planar Point Sets with Many Unit Distances. / OpenAI / v(Pj) Z / (9) / 2 / Finally, if 0  X E Aj, then  = Q2 is a nonzero algebraic integer, and for the chosen |
| #44 | 57.3–58.5s | vector shapes | Top half: grey-and-black dot lattice on white that shrinks into a vanishing grid. Bottom: Kane. Caption "for raw / creativity." | picture drifts up | white | — |
| #46 | 58.9–62.1s | data chart | Top half: white ChatGPT-style interface showing a Rubik's cube render and charts (OpenAI demo screen). Bottom: Kane. Caption "they could invent new solutions". | static frame, elements move inside it | ground #f9f9f9 · #0d0c10 #201c20 #7b7a73 #cacecf · drawn #110e10 #f9faf9 #333a60 #898d89 | ocally / in browser cube / D / OCommit / Summary /  Cube |
| #53 | 68.5–68.7s | vector shapes | Top half: gold dot lattice returns (same motif as the opening), shapes changing with each caption ("will forever / be marked / in history / as the day"). Bottom: Kane. | pull out 7%/s, picture drifts right | white, orange, yellow | will forever |
| #54 | 68.7–69.0s | vector shapes | Top half: gold dot lattice returns (same motif as the opening), shapes changing with each caption ("will forever / be marked / in history / as the day"). Bottom: Kane. | pull out 7%/s, picture drifts right | white, orange, yellow | be marked |
| #55 | 69.0–69.5s | vector shapes | Top half: gold dot lattice returns (same motif as the opening), shapes changing with each caption ("will forever / be marked / in history / as the day"). Bottom: Kane. | pull out 8%/s, picture drifts down | white, orange | be marked |
| #56 | 69.5–69.9s | vector shapes | Top half: gold dot lattice returns (same motif as the opening), shapes changing with each caption ("will forever / be marked / in history / as the day"). Bottom: Kane. | pull out 8%/s, picture drifts right | white, orange | in history |
| #57 | 69.9–71.9s | vector shapes | Top half: gold dot lattice returns (same motif as the opening), shapes changing with each caption ("will forever / be marked / in history / as the day"). Bottom: Kane. | pull out 98%/s, picture drifts right | white, orange | 1000 |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #21 | 23.0–24.8s | #0b2839 | #413530, centre (0.30, 0.29), radius 0.18 | #97684e #30393c #bfdad6 | 154 | 0.08 0.04 0.70 0.73 | near still |
| scene_02 | #22 | 24.8–25.3s | #0b2838 | #3f3733, centre (0.39, 0.44), radius 0.37 | #886551 #a1b5c1 #194d6e | 55 | 0.02 0.05 0.98 0.86 | near still |
| scene_03 | #23 | 25.3–25.7s | #0b2839 | #3e5b6d, centre (0.68, 0.68), radius 0.26 | #a88a75 #1469a1 #4b3227 | 18 | 0.05 0.04 0.94 0.50 | — |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–0.6s · 4 events**

- Ground #050608; other main colours #1b191b #3a3533 #654b3e #847668; drawn layer #9c795a #61463a #efdda0 #a2a19b
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 78%–100%, y 51%–55% · #1f1f31 · [crop](shots/shot_001_st_01.jpg)
- S2. never moves: shape / text block · x 3%–32%, y 56%–82% · #907e71 · [crop](shots/shot_001_st_02.jpg)
- S3. never moves: shape / text block · x 87%–100%, y 58%–66% · #525157 · [crop](shots/shot_001_st_03.jpg)
- S4. never moves: shape / text block · x 56%–63%, y 65%–73% · #fdfbf4 · [crop](shots/shot_001_st_04.jpg)
- S5. never moves: vertical line · x 1%–3%, y 65%–78% · #292522 · [crop](shots/shot_001_st_05.jpg)
- S6. never moves: shape / text block · x 92%–100%, y 67%–75% · #c8ba95 · [crop](shots/shot_001_st_06.jpg)
- S7. never moves: shape / text block · x 0%–13%, y 83%–88% · #0f203c · [crop](shots/shot_001_st_07.jpg)
- [crop L1](shots/shot_001_ly_01.jpg) [crop L2](shots/shot_001_ly_02.jpg) · Continuous layer: 17% of the frame moves through the whole shot (x 0%–100%, y 0%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 0.07–0.53s · middle (x 33%–67%, y 52%–61%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #4e280b · text “OpenAI just / just solved” · [crop](shots/shot_001_el_01.jpg)
2. 0.07–0.53s · bottom right (x 42%–98%, y 59%–91%) · changes, moves upward, ease-in-out · #644533 · [crop](shots/shot_001_el_02.jpg)
3. 0.07–0.13s · bottom (x 51%–76%, y 96%–100%) · disappears, instant · #2f231f · [crop](shots/shot_001_el_03.jpg)
4. 0.20–0.53s · bottom right (x 71%–100%, y 54%–84%) · changes, moves upward, linear · #5a4233 · [crop](shots/shot_001_el_04.jpg)

**Motion #2 0.6–1.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #10 8.5–9.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #15 14.3–16.5s · 4 events**

- Ground #030406; other main colours #1f1c1e #857c75 #3f3533 #5e5550; drawn layer #8a7b71 #b07847 #60483c #e6e2c9
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 71%–81%, y 50%–52% · #25303a · [crop](shots/shot_015_st_01.jpg)
- S2. never moves: shape / text block · x 67%–98%, y 51%–57% · #211e2c · [crop](shots/shot_015_st_02.jpg)
- S3. never moves: shape / text block · x 0%–33%, y 55%–88% · #8d7c6f · [crop](shots/shot_015_st_03.jpg)
- S4. never moves: shape / text block · x 71%–76%, y 57%–60% · #222d46 · [crop](shots/shot_015_st_04.jpg)
- S5. never moves: shape / text block · x 67%–71%, y 63%–65% · #21221a · [crop](shots/shot_015_st_05.jpg)
- S6. never moves: shape / text block · x 31%–36%, y 77%–79% · #191411 · [crop](shots/shot_015_st_06.jpg)
- [crop L1](shots/shot_015_ly_01.jpg) [crop L2](shots/shot_015_ly_02.jpg) · Continuous layer: 18% of the frame moves through the whole shot (x 11%–100%, y 5%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 14.37–15.77s · middle right (x 67%–100%, y 51%–72%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #18161a · [crop](shots/shot_015_el_01.jpg)
2. 15.24–16.44s · top (x 11%–89%, y 2%–46%) · appears, slides leftward, ease-in · #908f8a · [crop](shots/shot_015_el_02.jpg)
3. 15.51–15.91s · bottom right (x 60%–100%, y 75%–91%) · changes, ease-in-out · #231b1c · [crop](shots/shot_015_el_03.jpg)
4. 15.51–15.97s · bottom (x 53%–80%, y 89%–100%) · changes, moves downward, ease-in · #0c0a0d · [crop](shots/shot_015_el_04.jpg)

**Motion #21 23.0–24.8s · 0 events**

- Ground #002338; other main colours #052c46 #143c58 #151313 #36586f; drawn layer #27566f #7e3729 #b3793c #859eb0
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 15%–41%, y 3%–12% · #09060a · [crop](shots/shot_021_st_01.jpg)
- S2. never moves: shape / text block · x 7%–16%, y 5%–20% · #817a77 · [crop](shots/shot_021_st_02.jpg)
- S3. never moves: shape / text block · x 22%–31%, y 18%–22% · #0f0c0d · [crop](shots/shot_021_st_03.jpg)
- [crop L1](shots/shot_021_ly_01.jpg) [crop L2](shots/shot_021_ly_02.jpg) · Continuous layer: 9% of the frame moves through the whole shot (x 9%–71%, y 4%–89%), e.g. drifting gradients, particle flow, breathing glow

**Motion #22 24.8–25.3s · 0 events**

- Ground #002338; other main colours #07304c #042941 #295277 #161414; drawn layer #1c5681 #97acbc #823426 #bb8138
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–42%, y 3%–22% · #0c0a0c · [crop](shots/shot_022_st_01.jpg)
- S2. never moves: shape / text block · x 87%–94%, y 11%–21% · #06568f · [crop](shots/shot_022_st_02.jpg)
- S3. never moves: shape / text block · x 96%–100%, y 29%–42% · #a2b6c9 · [crop](shots/shot_022_st_03.jpg)
- S4. never moves: shape / text block · x 31%–36%, y 34%–47% · #a4b7c8 · [crop](shots/shot_022_st_04.jpg)
- S5. never moves: shape / text block · x 28%–77%, y 51%–61% · #993f22 · text “testing them all” · [crop](shots/shot_022_st_05.jpg)
- S6. never moves: shape / text block · x 6%–13%, y 57%–66% · #92a5b3 · [crop](shots/shot_022_st_06.jpg)
- S7. never moves: shape / text block · x 71%–77%, y 69%–78% · #065690 · [crop](shots/shot_022_st_07.jpg)
- S8. never moves: shape / text block · x 30%–35%, y 75%–88% · #a5b9c8 · [crop](shots/shot_022_st_08.jpg)
- Continuous layer: 1% of the frame moves through the whole shot (x 13%–31%, y 9%–23%), e.g. drifting gradients, particle flow, breathing glow

**Motion #23 25.3–25.7s · 2 events**

- Ground #002338; other main colours #0a3552 #1c5d96 #161414 #c7d3dc; drawn layer #0a609f #c9d6df #873b26 #968b75
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 21%–46%, y 3%–22% · #092e1e · [crop](shots/shot_023_st_01.jpg)
- S2. never moves: shape / text block · x 84%–100%, y 6%–27% · #0262a6 · [crop](shots/shot_023_st_02.jpg)
- S3. never moves: shape / text block · x 0%–17%, y 7%–38% · #0465a4 · [crop](shots/shot_023_st_03.jpg)
- S4. never moves: shape / text block · x 51%–67%, y 12%–29% · #0b3654 · [crop](shots/shot_023_st_04.jpg)
- S5. never moves: shape / text block · x 67%–100%, y 20%–41% · #0b3653 · [crop](shots/shot_023_st_05.jpg)
- S6. never moves: shape / text block · x 17%–42%, y 50%–69% · #0c3654 · [crop](shots/shot_023_st_06.jpg)
- S7. never moves: shape / text block · x 84%–100%, y 50%–87% · #becad2 · [crop](shots/shot_023_st_07.jpg)
- S8. never moves: shape / text block · x 17%–51%, y 69%–88% · #0f3856 · [crop](shots/shot_023_st_08.jpg)
1. 25.34–25.68s · top left (x 9%–33%, y 4%–21%) · changes, ease-in-out · #644a33 · [crop](shots/shot_023_el_01.jpg)
2. 25.34–25.68s · middle (x 29%–84%, y 50%–75%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #593f49 · text “Eventually,” · [crop](shots/shot_023_el_02.jpg)

**Motion #33 40.0–43.5s · 5 events**

- Ground #000002; other main colours #0d0c10 #232022 #413936 #6a574c; drawn layer #94735c #5f473a #d0a45e #dadacb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 71%–76%, y 50%–52% · #1b293b · [crop](shots/shot_033_st_01.jpg)
- S2. never moves: shape / text block · x 67%–100%, y 51%–57% · #1e1c2c · [crop](shots/shot_033_st_02.jpg)
- S3. never moves: shape / text block · x 0%–33%, y 55%–88% · #8d7b6f · [crop](shots/shot_033_st_03.jpg)
- S4. never moves: shape / text block · x 85%–100%, y 55%–65% · #525159 · [crop](shots/shot_033_st_04.jpg)
- S5. never moves: shape / text block · x 71%–83%, y 57%–62% · #222c43 · [crop](shots/shot_033_st_05.jpg)
- S6. never moves: shape / text block · x 51%–56%, y 59%–60% · #221a18 · [crop](shots/shot_033_st_06.jpg)
- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 11% of the frame moves through the whole shot (x 13%–100%, y 4%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 40.02–41.36s · bottom right (x 58%–80%, y 88%–100%) · changes, moves upward, ease-out · #1c1716 · [crop](shots/shot_033_el_01.jpg)
2. 41.56–43.49s · top (x 9%–91%, y 1%–47%) · changes, moves upward, ease-in · #76766f · [crop](shots/shot_033_el_02.jpg)
3. 41.69–43.02s · bottom right (x 78%–100%, y 84%–96%) · changes, moves leftward, ease-in-out · #1b1716 · [crop](shots/shot_033_el_03.jpg)
4. 42.69–43.22s · middle (x 33%–67%, y 55%–68%) · changes, scales up, ease-out · #1e1918 · text “in this case, / the solution / the AI model” · [crop](shots/shot_033_el_04.jpg)
5. 42.82–43.36s · top (x 11%–87%, y 4%–45%) · appears, slides rightward, ease-in-out · #787876 · [crop](shots/shot_033_el_05.jpg)

**Motion #36 46.3–50.3s · 5 events**

- Ground #050608; other main colours #18181b #474443 #2e2c2c #665b55; drawn layer #867b74 #55473f #ae7645 #ccc9bd
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 71%–80%, y 50%–52% · #26353c · [crop](shots/shot_036_st_01.jpg)
- S2. never moves: shape / text block · x 67%–83%, y 53%–57% · #221c29 · [crop](shots/shot_036_st_02.jpg)
- S3. never moves: shape / text block · x 0%–32%, y 56%–87% · #8f7d70 · [crop](shots/shot_036_st_03.jpg)
- [crop L1](shots/shot_036_ly_01.jpg) [crop L2](shots/shot_036_ly_02.jpg) · Continuous layer: 21% of the frame moves through the whole shot (x 0%–100%, y 0%–99%), e.g. drifting gradients, particle flow, breathing glow
1. 46.40–49.27s · bottom right (x 58%–80%, y 80%–99%) · changes, moves rightward, ease-out · #190e11 · [crop](shots/shot_036_el_01.jpg)
2. 46.87–49.74s · bottom right (x 47%–100%, y 50%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #34211b · [crop](shots/shot_036_el_02.jpg)
3. 47.74–50.20s · top (x 0%–100%, y 0%–51%) · appears, slides rightward, ease-in · #6e6d6d · [crop](shots/shot_036_el_03.jpg)
4. 49.07–50.20s · bottom right (x 82%–96%, y 78%–91%) · appears, slides leftward, ease-in-out · #3c372f · [crop](shots/shot_036_el_04.jpg)
5. 49.67–50.20s · bottom right (x 76%–98%, y 78%–90%) · changes, scales up, ease-in-out · #2a2727 · [crop](shots/shot_036_el_05.jpg)

**Motion #37 50.3–51.2s · 4 events**

- Ground #020305; other main colours #1b191c #59534f #3a302e #88796e; drawn layer #857870 #50433d #b17843 #d7d3be
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 71%–81%, y 50%–52% · #273137 · [crop](shots/shot_037_st_01.jpg)
- S2. never moves: shape / text block · x 67%–100%, y 51%–57% · #1e1c2d · [crop](shots/shot_037_st_02.jpg)
- S3. never moves: shape / text block · x 0%–33%, y 55%–88% · #8c7b6f · [crop](shots/shot_037_st_03.jpg)
- S4. never moves: shape / text block · x 66%–100%, y 55%–74% · #45414c · [crop](shots/shot_037_st_04.jpg)
- S5. never moves: shape / text block · x 38%–58%, y 59%–64% · #262119 · [crop](shots/shot_037_st_05.jpg)
- S6. never moves: shape / text block · x 87%–89%, y 68%–71% · #2f2c26 · [crop](shots/shot_037_st_06.jpg)
- S7. never moves: shape / text block · x 60%–64%, y 70%–74% · #372a17 · [crop](shots/shot_037_st_07.jpg)
- S8. never moves: shape / text block · x 36%–40%, y 78%–80% · #191413 · [crop](shots/shot_037_st_08.jpg)
- [crop L1](shots/shot_037_ly_01.jpg) [crop L2](shots/shot_037_ly_02.jpg) · Continuous layer: 6% of the frame moves through the whole shot (x 9%–91%, y 1%–95%), e.g. drifting gradients, particle flow, breathing glow
1. 50.37–50.57s · middle (x 7%–93%, y 44%–49%) · changes, ease-in-out · #090504 · [crop](shots/shot_037_el_01.jpg)
2. 50.37–50.70s · bottom right (x 69%–98%, y 68%–91%) · changes, moves downward, linear · #221b1a · [crop](shots/shot_037_el_02.jpg)
3. 50.57–50.77s · bottom right (x 56%–80%, y 89%–100%) · changes, moves leftward, ease-in-out · #191719 · [crop](shots/shot_037_el_03.jpg)
4. 50.77–51.17s · top (x 9%–89%, y 1%–45%) · changes, moves upward, ease-in-out · #000000 · [crop](shots/shot_037_el_04.jpg)

**Motion #42 54.3–55.6s · 6 events**

- Ground #fafafa; other main colours #0d0c10 #272224 #d7d7d7 #b1b1b1; drawn layer #100d0f #a9a8a9 #292426 #717171
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–100%, y 0%–26% · #fcfcfc · text “Planar Point Sets with Many Unit Distances / OpenAI / Abstract” · [crop](shots/shot_042_st_01.jpg)
- S2. never moves: shape / text block · x 22%–24%, y 18%–21% · #fcfcfc · [crop](shots/shot_042_st_02.jpg)
- S3. never moves: shape / text block · x 0%–100%, y 51%–100% · #0b0a0c · text “because for the / first time ever, / AI's” · [crop](shots/shot_042_st_03.jpg)
- S4. never moves: shape / text block · x 44%–49%, y 55%–56% · #09060a · text “because for the / first time ever, / AI's” · [crop](shots/shot_042_st_04.jpg)
- S5. never moves: shape / text block · x 40%–42%, y 59%–61% · #1b1817 · [crop](shots/shot_042_st_05.jpg)
- [crop L1](shots/shot_042_ly_01.jpg) [crop L2](shots/shot_042_ly_02.jpg) · Continuous layer: 33% of the frame moves through the whole shot (x 0%–100%, y 11%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 54.37–54.44s · top (x 11%–89%, y 24%–25%) · disappears, instant · #b0b0b0 · text “Abstract / For a finite planar set P, let v(P) be the number of unordered unit-distance pairs in P,” · [crop](shots/shot_042_el_01.jpg)
2. 54.37–54.77s · middle (x 0%–100%, y 46%–51%) · changes, moves leftward, ease-out · #fcfcfc · text “discriminants and class numbers are at most exponential in the extension degree. / Main Result / djoining i, these fields produce high-dimensional lattices with” · [crop](shots/shot_042_el_02.jpg)
3. 54.37–55.37s · bottom right (x 53%–96%, y 68%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #4d4137 · [crop](shots/shot_042_el_03.jpg)
4. 54.44–55.50s · top (x 11%–89%, y 12%–21%) · changes, unfolds upward (draw-on / grow / wipe), ease-out · #adadad · text “Planar Point Sets with Many Unit Distances / OpenAI / I OpenAI” · [crop](shots/shot_042_el_04.jpg)
5. 54.84–55.57s · top right (x 58%–82%, y 26%–27%) · appears, slides leftward, linear · #bcbabb · [crop](shots/shot_042_el_05.jpg)
6. 55.30–55.57s · top right (x 36%–100%, y 31%–32%) · appears, slides leftward, ease-in-out · #acabac · text “and let v(n) be the maximum of v(P) over all n-point planar sets. We prove that, for some / fixed & > 0, one has v(n)  n1+ for infinitely many n. This disproves the well-known unit / fixed & > 0, one has v(n)  n1+ for infinitely many n. This disproves the well-known unit.” · [crop](shots/shot_042_el_06.jpg)

**Motion #43 55.6–57.3s · 14 events**

- Ground #fafcfc; other main colours #0d0c10 #262226 #d9dcdb #886d5b; drawn layer #0f0d0f #fbfbfb #292528
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 76%–82%, y 2%–4% · #fdfdfd · [crop](shots/shot_043_st_01.jpg)
- S2. never moves: shape / text block · x 84%–96%, y 2%–4% · #fcfcfc · [crop](shots/shot_043_st_02.jpg)
- S3. never moves: shape / text block · x 89%–96%, y 6%–7% · #fcfcfc · [crop](shots/shot_043_st_03.jpg)
- S4. never moves: shape / text block · x 0%–100%, y 51%–100% · #0b090b · text “have shown / 4B / the ability” · [crop](shots/shot_043_st_04.jpg)
- S5. never moves: shape / text block · x 93%–100%, y 85%–86% · #131118 · [crop](shots/shot_043_st_05.jpg)
- S6. never moves: shape / text block · x 84%–98%, y 90%–94% · #0f0c11 · [crop](shots/shot_043_st_06.jpg)
- [crop L1](shots/shot_043_ly_01.jpg) [crop L2](shots/shot_043_ly_02.jpg) · Continuous layer: 27% of the frame moves through the whole shot (x 0%–100%, y 4%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 55.84–57.24s · top (x 20%–98%, y 19%–20%) · appears, slides leftward, ease-in-out · #202020 · text “Abstract / For a finite planar set P, let v(P) be the number of unordered unit-distance pairs in P, /  = IIb-1 9b-In the geometric part we also write D = Q2 for the corresponding” · [crop](shots/shot_043_el_01.jpg)
2. 55.84–56.57s · bottom right (x 87%–100%, y 61%–76%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #3c4151 · [crop](shots/shot_043_el_02.jpg)
3. 56.04–57.24s · top (x 2%–100%, y 24%–30%) · changes, moves rightward, ease-out · #fcfcfc · text “and let v(n) be the maximum of v(P) over all n-point planar sets. We prove that, for some / fixed & > 0, one has v(n)  n1+ for infinitely many n. This disproves the well-known unit. / distance conjecture from [Erd46].” · [crop](shots/shot_043_el_03.jpg)
4. 56.04–57.24s · top left (x 0%–36%, y 26%–30%) · changes, ease-in-out · #fcfcfc · text “distance conjecture from [Erd46]. / s give m = tf conjugate pairs of prime ideals of K:” · [crop](shots/shot_043_el_04.jpg)
5. 56.04–57.24s · middle left (x 0%–29%, y 36%–39%) · disappears, linear · #bfb9ba · text “gives” · [crop](shots/shot_043_el_05.jpg)
6. 56.04–57.24s · middle (x 0%–89%, y 39%–50%) · changes, moves leftward, linear · #e3e3e3 · text “discriminants and class numbers are at most exponential in the extension degree. / Main Result / finite set P C R2, let v(P) =#{{x,y} C P : |x-y| =1} and v(n) = max|P|=nv(P)” · [crop](shots/shot_043_el_06.jpg)
7. 56.04–57.24s · middle (x 33%–62%, y 55%–65%) · changes, moves downward, ease-in-out · #2e1f1b · text “have shown / the ability” · [crop](shots/shot_043_el_07.jpg)
8. 56.17–57.11s · bottom (x 40%–91%, y 74%–88%) · changes, moves rightward, ease-in · #574334 · [crop](shots/shot_043_el_08.jpg)
9. 56.64–57.17s · top right (x 58%–100%, y 9%–13%) · disappears, moves leftward, ease-in-out · #c8c8c8 · [crop](shots/shot_043_el_09.jpg)
10. 56.71–57.24s · middle (x 9%–100%, y 39%–51%) · changes, moves rightward, ease-in-out · #c6c6c6 · text “discriminants and class numbers are at most exponential in the extension degree. / Main Result / finite set P C R2, let v(P) =#{{x,y} C P : |x-y| =1} and v(n) = max|P|=nv(P)” · [crop](shots/shot_043_el_10.jpg)
11. 56.84–57.24s · top (x 0%–100%, y 16%–21%) · appears, linear · #202020 · text “Abstract / For a finite planar set P, let v(P) be the number of unordered unit-distance pairs in P, / and let v(n) be the maximum of v(P) over all n-point planar sets. We prove that, for some” · [crop](shots/shot_043_el_11.jpg)
12. 56.84–57.24s · middle (x 4%–100%, y 31%–37%) · appears, slides upward, ease-in · #c3c3c3 · text “pletely. After adjoining i, these fields produce high-dimensional lattices with many elements / whose images under every complex embedding have absolute value 1. Golod-Shafarevich / theory ensures existence of an infinite such tower, even after a quotient step making the pre-” · [crop](shots/shot_043_el_12.jpg)
13. 57.04–57.24s · top (x 0%–100%, y 0%–4%) · appears, slides rightward, ease-in · #c2c2c2 · text “v(Pj) Z / (9) / Finally, if 0  X E Aj, then  = Q2 is a nonzero algebraic integer, and for the chosen” · [crop](shots/shot_043_el_13.jpg)
14. 57.04–57.24s · middle right (x 78%–87%, y 61%–71%) · appears, slides rightward, ease-in · #835841 · [crop](shots/shot_043_el_14.jpg)

**Motion #44 57.3–58.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #46 58.9–62.1s · 11 events**

- Ground #f9f9f9; other main colours #0d0c10 #201c20 #7b7a73 #cacecf; drawn layer #110e10 #f9faf9 #333a60 #898d89
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–100%, y 51%–100% · #0b090b · text “invent / new solutions / for all kinds” · [crop](shots/shot_046_st_01.jpg)
- S2. never moves: shape / text block · x 53%–56%, y 58%–61% · #181312 · [crop](shots/shot_046_st_02.jpg)
- S3. never moves: shape / text block · x 87%–96%, y 90%–94% · #0d0b0f · [crop](shots/shot_046_st_03.jpg)
- [crop L1](shots/shot_046_ly_01.jpg) [crop L2](shots/shot_046_ly_02.jpg) · Continuous layer: 33% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
- In sequence: 3 same-size elements, 0.80s apart, about 1.60s each (items 1, 4, 6 below)
1. 59.00–61.27s · bottom right (x 58%–100%, y 61%–74%) · changes, moves rightward, ease-out · #503a38 · [crop](shots/shot_046_el_01.jpg)
2. 59.00–59.67s · bottom right (x 62%–73%, y 75%–82%) · disappears, ease-in-out · #643e2d · [crop](shots/shot_046_el_02.jpg)
3. 59.00–61.33s · bottom right (x 67%–87%, y 88%–92%) · appears, ease-in-out · #2a251b · [crop](shots/shot_046_el_03.jpg)
4. 59.60–61.20s · middle right (x 67%–100%, y 56%–71%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #181618 · [crop](shots/shot_046_el_04.jpg)
5. 59.87–61.40s · bottom right (x 56%–91%, y 90%–100%) · appears, ease-in-out · #30231a · [crop](shots/shot_046_el_05.jpg)
6. 60.60–62.00s · top (x 4%–73%, y 0%–9%) · changes, linear · #fbfcfc · text “in browser cube / Summary /  Cube” · [crop](shots/shot_046_el_06.jpg)
7. 60.60–61.60s · top right (x 78%–100%, y 5%–15%) · appears, slides leftward, ease-in-out · #fcfcfc · [crop](shots/shot_046_el_07.jpg)
8. 60.60–62.00s · top (x 7%–78%, y 8%–38%) · changes, moves rightward, linear · #f2f2f2 · text “http://127.0.0.1:5174 / Turn front face third time / Verfy H symmetry” · [crop](shots/shot_046_el_08.jpg)
9. 60.60–61.60s · top right (x 78%–100%, y 15%–38%) · changes, moves leftward, ease-in-out · #fcfcfc · text “Turn right face third / Turn right face third time / 1 assay with 96 wells” · [crop](shots/shot_046_el_09.jpg)
10. 60.60–61.67s · middle left (x 7%–44%, y 39%–48%) · disappears, moves leftward, ease-out · #c1c1c1 · [crop](shots/shot_046_el_10.jpg)
11. 60.60–61.93s · middle (x 4%–100%, y 50%–51%) · changes, moves leftward, ease-in-out · #47505c · [crop](shots/shot_046_el_11.jpg)

**Motion #53 68.5–68.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #54 68.7–69.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #55 69.0–69.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #56 69.5–69.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #57 69.9–71.9s · 0 events**

- No element motion measured (still picture or only slight changes)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 12.1–14.3s 1 shot
- 32.4–36.4s 4 shots
- 43.5–46.3s 2 shots
- 51.2–53.0s 3 shots
- 65.7–68.5s 2 shots

### Real material in the picture (the original files are needed)

35 shots, 44.21s (61%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #3–#7, #9, #11–#13, #19, #20, #24, #26, #31, #32, #41, #45, #47, #50, #58, 24.4s in all
- **clip from a film / series** (whole frame): shots #14, #27–#30, #34, #35, #38–#40, #51, #52, 13.6s in all
- **UI screenshot** (whole frame): shots #42, #43, #46, 6.1s in all
- **screen recording** (part of the frame x0% y0% w100% h50%): shots #42, #43, #46, 6.1s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #7 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #12 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #19 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #26 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #32 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #41 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #45 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #50 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #58 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

---
videomd: 1
part: remake
tokens: 8101
---

## Remake plan

### Step by step

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 30% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, screen recording, UI screenshot) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway, South Park kids
3. **Generate**: 4 calls (14 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up, eye level; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 16 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 51 shots at 1.6s each; 9 transitions under “Edit”
9. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 167 BPM, F major)
11. **Sound effects**: 4; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**3 3D render shots + 5 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 19 shots → 1 scene, 3 camera setups; code render / screen capture 6 shots → 1 code project (6 parts); film / TV footage 18 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #22–#25 | 23.7–27.9s | generate 5s, trim to 4.3s | reference images |
| G2 | #27 | 28.8–34.4s | 5.6s | reference images |
| G3 | #39, #40 | 57.8–59.6s | generate 4s, trim to 1.9s | reference images |
| G4 | #47 | 70.3–72.8s | generate 4s, trim to 2.5s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the subtitle, text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (8)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #22 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_022_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_023_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot023.png` |
| #24 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_024_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot024.png` |
| #25 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_025_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot025.png` |
| #27 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_027_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot027.png` |
| #39 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_039_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot039.png` |
| #40 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_040_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot040.png` |
| #47 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_047_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot047.png` |

- **#22 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: white slide from the paper video: "AI model for creating new backgrounds" with scene strip; bottom: Kallaway
- **#23 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated red-haired South Park-style character with "AI generated" tag; bottom: Kallaway
- **#24 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated South Park-style school building with "AI generated" tag; bottom: Kallaway
- **#25 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated South Park-style office interior with "AI generated" tag; bottom: Kallaway
- **#27 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: Simulation top-down map, agents roaming roads; bottom: Kallaway
- **#39 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: South Park-style Harrison Ford avatar (insert-anyone demo); bottom: Kallaway
- **#40 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame. Top: South Park-style Marc Andreessen avatar; bottom: Kallaway
- **#47 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: tweet screenshot from The Simulation account about seven original shows; bottom: Kallaway

**G1 · shots #22–#25 · 4.3s**

- reference images: source frames of shots #22, #23, #24, #25 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: white slide from the paper video: "AI model for creating new backgrounds" with scene strip; bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:00.959, the camera cuts to: Top: AI-generated red-haired South Park-style character with "AI generated" tag; bottom: Kallaway. (composition: <Picture 2>)
[Shot 3] At 00:02.085, the camera cuts to: Top: AI-generated South Park-style school building with "AI generated" tag; bottom: Kallaway. (composition: <Picture 3>)
[Shot 4] At 00:03.211, the camera cuts to: Top: AI-generated South Park-style office interior with "AI generated" tag; bottom: Kallaway. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #27 · 5.6s**

- reference images: source frames of shots #27 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: Simulation top-down map, agents roaming roads; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #39, #40 · 1.9s**

- reference images: source frames of shots #39, #40 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: South Park-style Harrison Ford avatar (insert-anyone demo); bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:00.918, the camera cuts to: Top: South Park-style Marc Andreessen avatar; bottom: Kallaway. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #47 · 2.5s**

- reference images: source frames of shots #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: tweet screenshot from The Simulation account about seven original shows; bottom: Kallaway. (composition: <Picture 1>)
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

**S1**: shots #1, #3, #5, #8, #12, #20, #21, #26, #28, #30, #32, #36, #38, #41, #44, #46, #48, #49, #51 (23.65s on screen); Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #1, #5, #8, #20, #21, #26, #28, #30, #36, #38, #41, #44, #46, #51, 16.27s on screen, shoot about 44.3s
- Setup close-up · handheld · pan / track/push-in: shots #32, #48, 5.25s on screen, shoot about 9.3s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pan / track/push-in: shots #3, #12, #49, 2.13s on screen, shoot about 8.1s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #11 (11.5–15.6s); #11 use real screen recordings
- Part 2: shots #29 (35.2–37.7s); #29 use real screen recordings
- Part 3: shots #31 (38.5–41.0s); #31 use real screen recordings
- Part 4: shots #33 (43.5–44.7s); #33 use real screen recordings
- Part 5: shots #37 (51.6–56.0s); #37 use real screen recordings
- Part 6: shots #45 (67.2–68.7s); #45 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #11 | 11.5–15.6s | UI / document | Top: screen recording of the Simulation top-down map with tiny agent characters walking; bottom: Kallaway. | static frame, elements move inside it | ground #f5fcfc · #100a0b #665b59 #432f28 #a26f4b · drawn #f2f7f9 #17100e #545056 #edce7d | Randy / It's insane. / ar-tman / Stan / Kyle / Kenny |
| #29 | 35.2–37.7s | UI / document | Top: Simulation map with agents entering buildings; bottom: Kallaway. | static frame, elements move inside it | ground #f2fbfb · #0b0a0c #4f4848 #716462 #372526 · drawn #160f0f #ecf9fa #4b474f #f0d265 | In this example, / SIMULATJON / Che / Showrunner System / Welcome to the show runner subroutine. Try to come up with e / the system with e few of you. |
| #31 | 38.5–41.0s | kinetic type | Top: screen recording of the Simulation UI with a prompt panel; bottom: Kallaway. | static | ground #f2fbfb · #0b0a0c #4c4849 #71605c #3a2526 · drawn #150f10 #f5fcfb #4d4850 | Showrunner System / Welcome to the show runner subroutine. Try to come up with e / the system with a few of your own idess of whst should heppen.. / the system with a few of your own idess of what should heppen. / suitable title for the story you are about / suitable title for the story you are about. |
| #33 | 43.5–44.7s | vector shapes | Top: Simulation UI with running log panel; bottom: Kallaway. | static | ground #f3fafa · #0b0a0c #544e4f #3a2a2b #6f6c76 · drawn #161011 #f5fcfc #534d59 | Showrunner System / eubroutine. Try to come up with e / suitable title for the story you are about to simulate. Next prompt / the / system with a few of your own ideas of what should heppen. / Title |
| #37 | 51.6–56.0s | UI / document | Top: Simulation map with a settings overlay panel (cast, prompt), scroll through UI; bottom: Kallaway. | static | ground #f3fafa · #0a080b #241d2b #6b666d #4b413f · drawn #1d151a #fcfcfc #e7c36d | THE SIMULATIO / THE STMULATIO / HE SIMULATIO / HE STMULATIO / HE STMOLATTO / Edward |
| #45 | 67.2–68.7s | kinetic type | Top: screenshot of the Fable paper tweet "Announcing our paper on Generative TV & Showrunner Agents" over a map video; bottom: Kallaway. | static | ground #0a080b · #f4f8f9 #7a737b #605045 #3c2823 · drawn #fcfcfc #816552 #f2d469 #8db9cb | own the IP. / But they do have / @fablesimulation / Announcing our paper on Generative TV & Showrunner Agents! / Create episodes of TV shows with a prompt - SHOW-1 will write, / animate, direct, voice, edit for you. |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #11 11.5–15.6s · 8 events**

- Ground #f5fcfc; other main colours #100a0b #665b59 #432f28 #a26f4b; drawn layer #f2f7f9 #17100e #545056 #edce7d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_011_ly_01.jpg) [crop L2](shots/shot_011_ly_02.jpg) · Continuous layer: 50% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 12.20–15.34s · bottom right (x 69%–93%, y 94%–100%) · appears, unfolds leftward (draw-on / grow / wipe), ease-out · #352320 · [crop](shots/shot_011_el_01.jpg)
2. 12.47–14.14s · bottom right (x 67%–71%, y 79%–89%) · appears, unfolds leftward (draw-on / grow / wipe), ease-out · #7e5344 · [crop](shots/shot_011_el_02.jpg)
3. 13.00–13.54s · middle left (x 7%–22%, y 36%–39%) · disappears, ease-in-out · #6c6166 · [crop](shots/shot_011_el_03.jpg)
4. 14.60–15.40s · top left (x 0%–40%, y 0%–25%) · changes, moves rightward, ease-in-out · #6f656b · text “ar-tman / Edward / Charlie Fink” · [crop](shots/shot_011_el_04.jpg)
5. 14.60–15.40s · middle left (x 0%–40%, y 29%–39%) · appears, ease-in-out · #615d61 · text “Ms. Margeu / Ms.Margeu / Ms. Margeux” · [crop](shots/shot_011_el_05.jpg)
6. 14.74–15.40s · top left (x 9%–29%, y 26%–27%) · appears, slides rightward, ease-in-out · #fdfdfd · text “Meryl Streep” · [crop](shots/shot_011_el_06.jpg)
7. 14.94–15.40s · top right (x 69%–100%, y 4%–11%) · appears, slides leftward, ease-in · #6e6568 · text “Dean” · [crop](shots/shot_011_el_07.jpg)
8. 15.00–15.40s · middle left (x 13%–31%, y 40%–46%) · appears, slides leftward, ease-in · #467585 · [crop](shots/shot_011_el_08.jpg)

**Motion #29 35.2–37.7s · 2 events**

- Ground #f2fbfb; other main colours #0b0a0c #4f4848 #716462 #372526; drawn layer #160f0f #ecf9fa #4b474f #f0d265
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–36%, y 0%–25% · #fdfdfd · text “the system with e few of you. / Title / Prompt” · [crop](shots/shot_029_st_01.jpg)
- S2. never moves: shape / text block · x 56%–98%, y 0%–24% · #fdfdfd · text “SIMULATJON / Che / Marsh” · [crop](shots/shot_029_st_02.jpg)
- S3. never moves: shape / text block · x 0%–82%, y 49%–100% · #090608 · text “a high level / prompt of what / to happen.” · [crop](shots/shot_029_st_03.jpg)
- S4. never moves: shape / text block · x 62%–100%, y 49%–79% · #382c1c · [crop](shots/shot_029_st_04.jpg)
- [crop L1](shots/shot_029_ly_01.jpg) [crop L2](shots/shot_029_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 35.23–36.09s · top (x 0%–100%, y 0%–50%) · changes, moves leftward, ease-in · #706b6e · text “SIMULATJON / Che / Marsh” · [crop](shots/shot_029_el_01.jpg)
2. 35.23–35.63s · bottom right (x 76%–91%, y 82%–100%) · changes, moves rightward, ease-out · #080506 · [crop](shots/shot_029_el_02.jpg)

**Motion #31 38.5–41.0s · 2 events**

- Ground #f2fbfb; other main colours #0b0a0c #4c4849 #71605c #3a2526; drawn layer #150f10 #f5fcfb #4d4850
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 38%–42%, y 52%–55% · #090608 · [crop](shots/shot_031_st_01.jpg)
- S2. never moves: shape / text block · x 44%–53%, y 78%–80% · #7b5d48 · [crop](shots/shot_031_st_02.jpg)
- [crop L1](shots/shot_031_ly_01.jpg) [crop L2](shots/shot_031_ly_02.jpg) · Continuous layer: 12% of the frame moves through the whole shot (x 9%–100%, y 25%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 38.52–38.59s · middle (x 22%–78%, y 34%–45%) · changes, instant · #564a53 · text “RANDY MAASH / Pro tip:Smokinge little something / feel uninspired just talk to folks down.” · [crop](shots/shot_031_el_01.jpg)
2. 39.32–40.12s · bottom right (x 60%–100%, y 75%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #0c0908 · [crop](shots/shot_031_el_02.jpg)

**Motion #33 43.5–44.7s · 1 events**

- Ground #f3fafa; other main colours #0b0a0c #544e4f #3a2a2b #6f6c76; drawn layer #161011 #f5fcfc #534d59
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 62% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 43.57–44.44s · bottom right (x 69%–100%, y 82%–100%) · changes, moves leftward, ease-in-out · #100b09 · [crop](shots/shot_033_el_01.jpg)

**Motion #37 51.6–56.0s · 7 events**

- Ground #f3fafa; other main colours #0a080b #241d2b #6b666d #4b413f; drawn layer #1d151a #fcfcfc #e7c36d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–69%, y 41%–100% · #090608 · text “customization / SIMULATE STORY / to a scene.” · [crop](shots/shot_037_st_01.jpg)
- S2. never moves: shape / text block · x 62%–100%, y 41%–72% · #cb9b54 · [crop](shots/shot_037_st_02.jpg)
- [crop L1](shots/shot_037_ly_01.jpg) [crop L2](shots/shot_037_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 9%–89%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 51.70–51.97s · top (x 0%–100%, y 0%–49%) · changes, moves leftward, ease-in-out · #f7eeed · text “THE SIMULATIO / Edward / Elon Musk” · [crop](shots/shot_037_el_01.jpg)
2. 52.50–52.83s · top (x 22%–78%, y 5%–49%) · changes, moves upward, ease-in-out · #222030 · text “Elon Musk / Tom Cruise / MA.ANDREESSEN MA.” · [crop](shots/shot_037_el_02.jpg)
3. 53.17–53.57s · bottom right (x 76%–100%, y 65%–79%) · changes, moves leftward, ease-in-out · #8d614b · [crop](shots/shot_037_el_03.jpg)
4. 53.30–53.83s · bottom right (x 76%–100%, y 84%–100%) · changes, moves leftward, ease-in-out · #4b3620 · [crop](shots/shot_037_el_04.jpg)
5. 53.37–53.90s · top (x 24%–98%, y 5%–36%) · changes, moves rightward, linear · #1e1b33 · text “Elon Musk / Tom Cruise / MA.ANDREESSEN MA.” · [crop](shots/shot_037_el_05.jpg)
6. 54.83–55.90s · bottom right (x 64%–73%, y 91%–100%) · appears, slides upward, ease-in-out · #906d5a · [crop](shots/shot_037_el_06.jpg)
7. 55.50–55.90s · bottom (x 60%–69%, y 92%–100%) · appears, scales up, linear · #916c5a · [crop](shots/shot_037_el_07.jpg)

**Motion #45 67.2–68.7s · 4 events**

- Ground #0a080b; other main colours #f4f8f9 #7a737b #605045 #3c2823; drawn layer #fcfcfc #816552 #f2d469 #8db9cb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_045_ly_01.jpg) [crop L2](shots/shot_045_ly_02.jpg) · Continuous layer: 50% of the frame moves through the whole shot (x 2%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 67.22–67.35s · bottom right (x 78%–93%, y 79%–100%) · changes, moves downward, instant · #090608 · [crop](shots/shot_045_el_01.jpg)
2. 67.55–67.75s · top (x 16%–82%, y 6%–9%) · disappears, moves rightward, linear · #cbcfcf · text “Announcing our paper on Generative TV & Showrunner Agents! / Create episodes of TV shows with a prompt - SHOW-1 will write,” · [crop](shots/shot_045_el_02.jpg)
3. 67.55–67.75s · top (x 56%–71%, y 29%–34%) · disappears, scales up, linear · #817a8d · [crop](shots/shot_045_el_03.jpg)
4. 67.55–67.75s · middle (x 2%–98%, y 48%–50%) · changes, ease-in-out · #8f8c8d · text “own the IP.” · [crop](shots/shot_045_el_04.jpg)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.4–1.5s 1 shot
- 2.0–5.5s 1 shot
- 6.3–8.4s 2 shots
- 9.4–11.5s 2 shots
- 16.3–21.6s 7 shots
- 44.7–50.8s 2 shots
- 62.6–65.7s 2 shots
- 76.5–78.2s 1 shot

### Real material in the picture (the original files are needed)

44 shots, 67.44s (85%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #3, #5, #8, #12, #20, #21, #26, #28, #30, #32, #36, #38, #41, #44, #46, #48, #49, #51, 23.6s in all
- **clip from a film / series** (whole frame): shots #2, #4, #6, #7, #9, #10, #13–#19, #34, #35, #42, #43, #50, 24.9s in all
- **UI screenshot** (whole frame): shots #11, #29, #31, #33, #37, #45, 16.3s in all
- **screen recording** (part of the frame x0% y0% w100% h48%): shots #11, 4.1s in all
- **screen recording** (part of the frame x4% y13% w93% h25%): shots #47, 2.5s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 19 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #3 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #5 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #8 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #12 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #20 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #21 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #26 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #28 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #30 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #32 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #36 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #38 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #41 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #44 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #46 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #48 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #49 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #51 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

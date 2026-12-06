---
videomd: 1
part: remake
tokens: 6102
---

## Remake plan

### Step by step

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 38% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 28 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 1 call (2 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: where the original voice comes from is to confirm; record it yourself or use TTS; 10 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 52 shots at 1.1s each; 7 transitions under “Edit”
9. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 138 BPM, F major)
11. **Sound effects**: 2; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**2 AI video shots + 1 3D render shot → 1 generation unit, 1 MiniMax H3 / H3 Max call; live action 17 shots → 1 scene, 1 camera setup; code render / screen capture 1 shot → 1 code project; film / TV footage 31 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #21–#23 | 24.2–26.3s | generate 4s, trim to 2.1s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (3)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #21 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_021_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot021.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #21 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #21 (locks Kane Kallaway look and outfit); `shots/shot_023_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot023.png` |

- **#21 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Collage of Neymar photos above host
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #21's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Collage above host
- **#23 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #21's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Neymar Instagram profile screenshot above host

**G1 · shots #21–#23 · 2.1s**

- reference images: source frames of shots #21, #22, #23 (subtitles erased)
- Acting #21: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)
- Acting #22: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)
- Acting #23: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Collage of Neymar photos above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 1>)
[Shot 2] At 00:00.626, the camera cuts to: Collage above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 2>)
[Shot 3] At 00:01.252, the camera cuts to: Neymar Instagram profile screenshot above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 3>)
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

**S1**: shots #1, #3, #6, #11, #13, #15, #17, #19, #24, #27, #31, #34, #38, #40, #41, #45, #50 (21.52s on screen); home studio, dark shelves, warm key light, shallow depth
- Lighting: three-quarter key + fill (standard set-up), key light frame right, three-quarter front, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #1, #3, #6, #11, #13, #15, #17, #19, #24, #27, #31, #34, #38, #40, #41, #45, #50, 21.52s on screen, shoot about 55.5s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #20 (21.6–24.2s); #20 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #20 | 21.6–24.2s | data chart | Instagram most-followed ranking table above host | picture drifts up | ground #eaeff2 · #0d0a0d #594940 #8e6b58 #becbdc · drawn #160f0e #564139 #8c95aa #f2f4ee | 7 / @arianagrande / Ariana Grande / 378 / Musician, actress and businesswon / Television personality, model and |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #20 21.6–24.2s · 11 events**

- Ground #eaeff2; other main colours #0d0a0d #594940 #8e6b58 #becbdc; drawn layer #160f0e #564139 #8c95aa #f2f4ee
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_020_ly_01.jpg) [crop L2](shots/shot_020_ly_02.jpg) · Continuous layer: 44% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 21.67–23.54s · top (x 36%–69%, y 6%–20%) · changes, moves rightward, linear · #dfebf7 · text “315 / Khloe Kardashian / 311” · [crop](shots/shot_020_el_01.jpg)
2. 21.67–23.54s · top (x 38%–69%, y 26%–32%) · appears, linear · #d7dadd · text “250 / 225 / 224” · [crop](shots/shot_020_el_02.jpg)
3. 21.67–23.54s · middle (x 40%–62%, y 36%–42%) · appears, linear · #a1827d · text “212 / 204” · [crop](shots/shot_020_el_03.jpg)
4. 22.00–23.54s · middle (x 42%–69%, y 34%–35%) · appears, ease-in-out · #be9999 · text “224 / 213 / 212” · [crop](shots/shot_020_el_04.jpg)
5. 22.34–23.54s · top (x 38%–62%, y 28%–30%) · appears, slides rightward, linear · #d8dadd · text “225” · [crop](shots/shot_020_el_05.jpg)
6. 22.40–23.54s · middle (x 38%–69%, y 38%–39%) · appears, linear · #b7abb7 · text “212 / 204” · [crop](shots/shot_020_el_06.jpg)
7. 22.67–23.54s · top (x 38%–69%, y 11%–24%) · appears, slides downward, linear · #d9dadf · text “303 / 293 / 282” · [crop](shots/shot_020_el_07.jpg)
8. 23.07–23.54s · top right (x 82%–100%, y 11%–17%) · appears, ease-in · #a69999 · text “Sportswear multinational /  Model and television personality” · [crop](shots/shot_020_el_08.jpg)
9. 23.14–23.54s · middle (x 40%–69%, y 35%–45%) · appears, linear · #afadc9 · text “213 / 212 / 204” · [crop](shots/shot_020_el_09.jpg)
10. 23.34–23.54s · top (x 40%–62%, y 25%–32%) · appears, linear · #d7dadd · text “250 / 225 / 224” · [crop](shots/shot_020_el_10.jpg)
11. 23.34–24.14s · bottom right (x 62%–100%, y 78%–96%) · changes, moves downward, ease-in · #7b5b49 · [crop](shots/shot_020_el_11.jpg)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 1.5–3.5s 1 shot
- 4.5–6.4s 2 shots
- 7.1–9.8s 4 shots
- 10.9–12.6s 1 shot
- 14.5–16.5s 1 shot
- 17.5–18.4s 1 shot
- 19.2–20.4s 1 shot
- 27.4–30.8s 2 shots
- 31.6–33.8s 3 shots
- 35.2–36.9s 2 shots
- 39.0–40.4s 3 shots
- 42.2–44.1s 1 shot
- 46.2–48.7s 3 shots
- 50.4–53.8s 4 shots
- 55.0–57.1s 2 shots

### Real material in the picture (the original files are needed)

50 shots, 55.85s (98%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #3, #6, #11, #13, #15, #17, #19, #24, #27, #31, #34, #38, #40, #41, #45, #50, 21.5s in all
- **clip from a film / series** (whole frame): shots #2, #4, #5, #7–#10, #12, #14, #16, #18, #25, #26, #28–#30, #32, #33, #35–#37, #39, #42–#44, #46–#49, #51, #52, 30.9s in all
- **UI screenshot** (whole frame): shots #20, 2.6s in all
- **screen recording** (part of the frame x0% y0% w100% h67%): shots #20, 2.6s in all
- **screen recording** (part of the frame x0% y4% w100% h44%): shots #23, 0.9s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 52 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #2 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #3 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #4 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #5 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #6 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #7 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #8 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #9 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #10 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #11 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #12 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #13 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #14 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #15 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #16 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #17 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #18 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #19 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #20 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #21 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #22 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #23 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #24 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #25 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #26 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #27 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #28 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #29 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #30 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #31 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #32 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #33 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #34 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #35 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #36 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #37 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #38 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #39 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #40 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #41 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #42 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #43 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #44 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #45 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #46 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #47 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #48 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #49 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #50 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #51 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #52 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change

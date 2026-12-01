---
videomd: 1
part: remake
tokens: 11661
---

## Remake plan

### Step by step

This is a talking head. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 24 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”
3. **Shoot**: phone held vertical, mostly close-up, eye level; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Generate**: 12 calls (26 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
5. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
6. **Voice**: where the original voice comes from is to confirm; record it yourself or use TTS; 16 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
7. **Edit**: follow the order and lengths in the shot list; the original has 63 shots at 1.4s each; 15 transitions under “Edit”
8. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
9. **Music**: find a track at the same tempo and mood (source: to confirm, about 92 BPM, F major)
10. **Sound effects**: 4; place similar ones from a library at the times under “Sound”
11. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**3 2D animation shots + 16 AI video shots → 12 generation units, 12 MiniMax H3 / H3 Max calls; live action 21 shots → 1 scene, 4 camera setups; code render / screen capture 7 shots → 1 code project (5 parts); film / TV footage 16 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #3, #4 | 3.5–5.8s | generate 4s, trim to 2.2s | reference images |
| G2 | #7, #8 | 9.0–12.0s | generate 4s, trim to 3.0s | reference images |
| G3 | #14 | 16.6–17.9s | generate 4s, trim to 1.3s | reference images |
| G4 | #16 | 18.7–20.2s | generate 4s, trim to 1.5s | reference images |
| G5 | #31 | 34.9–36.6s | generate 4s, trim to 1.8s | reference images |
| G6 | #34, #35 | 39.7–42.0s | generate 4s, trim to 2.2s | reference images |
| G7 | #37, #38 | 44.0–48.3s | generate 5s, trim to 4.2s | reference images |
| G8 | #40 | 49.4–52.3s | generate 4s, trim to 2.9s | reference images |
| G9 | #42 | 56.7–58.0s | generate 4s, trim to 1.3s | reference images |
| G10 | #51 | 71.4–73.0s | generate 4s, trim to 1.5s | reference images |
| G11 | #56–#59 | 79.1–82.0s | generate 4s, trim to 2.8s | reference images |
| G12 | #60 | 82.0–82.9s | generate 4s, trim to 0.9s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle, counter, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (19)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #3 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_003_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #7 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_007_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot007.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #14 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_014_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot014.png` |
| #16 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_016_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot016.png` |
| #31 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_031_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot031.png` |
| #34 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_034_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot034.png` |
| #35 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_035_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot035.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #38 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_038_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot038.png` |
| #40 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_040_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot040.png` |
| #42 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_042_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot042.png` |
| #51 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_051_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot051.png` |
| #56 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_056_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot056.png` |
| #57 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_057_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot057.png` |
| #58 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_058_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot058.png` |
| #59 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_059_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot059.png` |
| #60 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #3 (locks Kane Kallaway look and outfit); `shots/shot_060_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot060.png` |

- **#3 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. subject in the lower middle of the frame. Cartoon of a character swimming in a pile of cash on a yellow car, big green '$1.7B' title
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. subject in the lower middle of the frame. Same cartoon with a 'no' hand-cross emoji over the 'B'
- **#7 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. close-up, subject in the upper right of the frame, camera push-in. Cut-out of Messi in pink Inter Miami kit over the club badge
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Inter Miami badge over a pitch, slow push
- **#14 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Messi in a Saudi robe holding the World Cup trophy
- **#16 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Inter Miami executives and Beckham in suits, slow push
- **#31 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. centred, head at top third of the cropped half; lower half of the frame is the subtitle zone; vertical 9:16. Full talking head with a Tom and Jerry cartoon inset (Jerry carving ham)
- **#34 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. adidas store with a photo of Messi drinking from a bottle in Barca kit
- **#35 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Messi in a bright green jacket; small adidas logo kept bottom-left
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Michael Jordan in Bulls jersey holding Jordans
- **#38 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Black-and-white photo of the Jordan/Nike signing, slow push
- **#40 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Messi with Beckham and others in a group photo
- **#42 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the upper middle of the frame. Black-and-white Succession cast poster
- **#51 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the upper left of the frame, camera push-in. Messi next to a heap of cash and Inter Miami tickets
- **#56 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. LeBron James in Lakers 6
- **#57 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Steph Curry wiping his face
- **#58 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Patrick Mahomes yelling
- **#59 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Mike Trout pointing
- **#60 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #3's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Sidney Crosby in Penguins gear

**G1 · shots #3, #4 · 2.2s**

- reference images: source frames of shots #3, #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Cartoon of a character swimming in a pile of cash on a yellow car, big green '$1.7B' title. (composition: <Picture 1>)
[Shot 2] At 00:01.251, the camera cuts to: Same cartoon with a 'no' hand-cross emoji over the 'B'. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #7, #8 · 3.0s**

- reference images: source frames of shots #7, #8 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Cut-out of Messi in pink Inter Miami kit over the club badge. (composition: <Picture 1>)
[Shot 2] At 00:02.044, the camera cuts to: Inter Miami badge over a pitch, slow push. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #14 · 1.3s**

- reference images: source frames of shots #14 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Messi in a Saudi robe holding the World Cup trophy. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #16 · 1.5s**

- reference images: source frames of shots #16 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Inter Miami executives and Beckham in suits, slow push. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #31 · 1.8s**

- reference images: source frames of shots #31 (subtitles erased)
- Acting #31 (key): excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis (voice first, then drive, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Full talking head with a Tom and Jerry cartoon inset (Jerry carving ham).Acting (moderate, not exaggerated): Eyes locked on the lens, eyebrows lift on the stress word, hands gesture at chest height, small lean-in. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #34, #35 · 2.2s**

- reference images: source frames of shots #34, #35 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] adidas store with a photo of Messi drinking from a bottle in Barca kit. (composition: <Picture 1>)
[Shot 2] At 00:01.126, the camera cuts to: Messi in a bright green jacket; small adidas logo kept bottom-left. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #37, #38 · 4.2s**

- reference images: source frames of shots #37, #38 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Michael Jordan in Bulls jersey holding Jordans. (composition: <Picture 1>)
[Shot 2] At 00:01.877, the camera cuts to: Black-and-white photo of the Jordan/Nike signing, slow push. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #40 · 2.9s**

- reference images: source frames of shots #40 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Messi with Beckham and others in a group photo. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #42 · 1.3s**

- reference images: source frames of shots #42 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Black-and-white Succession cast poster. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #51 · 1.5s**

- reference images: source frames of shots #51 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Messi next to a heap of cash and Inter Miami tickets. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G11 · shots #56–#59 · 2.8s**

- reference images: source frames of shots #56, #57, #58, #59 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] LeBron James in Lakers 6. (composition: <Picture 1>)
[Shot 2] At 00:00.792, the camera cuts to: Steph Curry wiping his face. (composition: <Picture 2>)
[Shot 3] At 00:01.501, the camera cuts to: Patrick Mahomes yelling. (composition: <Picture 3>)
[Shot 4] At 00:02.210, the camera cuts to: Mike Trout pointing. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G12 · shots #60 · 0.9s**

- reference images: source frames of shots #60 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, neutral tones, background sharp.
[Shot 1] Sidney Crosby in Penguins gear. (composition: <Picture 1>)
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

**S1**: shots #1, #5, #10, #11, #15, #18, #24, #30, #33, #36, #39, #41, #43, #45, #46, #50, #54, #55, #61–#63 (31.11s on screen); Home studio, Wall of cubbies, records and art, magenta LED left, warm lamp right
- Lighting: soft key from front, coloured practicals behind
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #1, #5, #11, #15, #24, #36, #39, #41, #45, #54, #63, 20.23s on screen, shoot about 42.2s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #10, #18, #33, #43, #46, #50, #61, 7.22s on screen, shoot about 21.2s
- Setup extreme close-up · handheld · pan / track/pull-out: shots #30, #55, 2.88s on screen, shoot about 6.9s
- Setup extreme close-up · fixed camera (tripod / mount / on the desk) · static: shots #62, 0.79s on screen, shoot about 2.8s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #9 (12.0–13.0s)
- Part 2: shots #12, #13 (14.4–16.6s); #12, #13 use real screen recordings
- Part 3: shots #25 (28.6–29.9s)
- Part 4: shots #49 (69.2–70.6s)
- Part 5: shots #52, #53 (73.0–76.4s); #53 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #9 | 12.0–13.0s | vector shapes | US map of MLS territories, white ground, slow zoom. | static | white, red | in the American Soccer League (MLS) / Now the rumors are / NISA |
| #12 | 14.4–15.3s | data chart | Tweet card by a transfer reporter, dark background: Al Hilal bid for Messi. | static | ground #191f26 · #0b0b0f #f9faf5 #5b4843 #92695a · drawn #fcfcfa #694e46 #a0735f #efc1aa | $450M per year / Fabrizio Romano / @FabrizioRomano / * Understand Al Hilal sent an official bid to Leo Messi: salary worth / Understand Al Hilal sent an official bid to Leo Messi: salary worth / more than 400m/year. |
| #13 | 15.3–16.6s | kinetic type | Same tweet with yellow highlight on 'more than 400m/year'. | static | ground #201e23 · #f7faf9 #0b0b0f #57403b #8e6554 · drawn #fcfbf8 #7f5b50 #d8a496 | Fabrizio Romano / @FabrizioRomano / Understand Al Hilal sent an official bid to Leo Messi: / more than 400m/year. |
| #25 | 28.6–29.9s | vector shapes | Apple and MLS badges centred on a pitch graphic. | static frame, elements move inside it | green | Apple paid $2.5B / MLS |
| #49 | 69.2–70.6s | vector shapes | Purple flag graphic cutting to an MLS crowd. | static frame, elements move inside it | purple, white, red | as its face. / Inter Miami, |
| #52 | 73.0–74.7s | data chart | Inter Miami badge with Messi and ticket prices '$29' and '$467'. | push in 3%/s, picture drifts left | white, red, orange | MIAMI / of America Stadium. Charlotte, NC / NORTHGATE / FUTBO / $10,000.00 / arlotte FC vs.Inter MiamiCF |
| #53 | 74.7–76.4s | data chart | Stadium seating-map ticket page. | push in 1%/s, picture drifts left | ground #e3e8eb · #0b0b0f #aab1c3 #5e4941 #09679d · drawn #e4e7f0 #190e0e #d29878 #ffefb0 | rlotte FC vs.Inter Miami CF / More Info / Oct216:00 PM / of America Stadium, Charlotte, NC / lotte FC vs.Inter MiamiCF / More info |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #9 12.0–13.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #12 14.4–15.3s · 2 events**

- Ground #191f26; other main colours #0b0b0f #f9faf5 #5b4843 #92695a; drawn layer #fcfcfa #694e46 #a0735f #efc1aa
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 36%–93%, y 14%–19% · #fdfdfd · text “* Understand Al Hilal sent an official bid to Leo Messi: salary worth / Understand Al Hilal sent an official bid to Leo Messi: salary worth” · [crop](shots/shot_012_st_01.jpg)
- S2. never moves: shape / text block · x 7%–93%, y 20%–35% · #fdfdfd · text “* Understand Al Hilal sent an official bid to Leo Messi: salary worth / more than 400m/year. / O Leo's absolute priority: continue in Europe.” · [crop](shots/shot_012_st_02.jpg)
- S3. never moves: shape / text block · x 7%–33%, y 31%–34% · #fdfdfd · [crop](shots/shot_012_st_03.jpg)
- S4. never moves: horizontal line · x 36%–69%, y 31%–32% · #fdfdfd · text “O Barcelona, waiting on FFP to send bid and open talks. / O psG bid, not accepted at this stage as Messi wanted sporting / O Barcelona, waiting on FFP to send bid and open talks..” · [crop](shots/shot_012_st_04.jpg)
- S5. never moves: shape / text block · x 0%–100%, y 48%–100% · #815d4b · text “$450M per year” · [crop](shots/shot_012_st_05.jpg)
- S6. never moves: shape / text block · x 58%–60%, y 64%–66% · #a7776d · [crop](shots/shot_012_st_06.jpg)
- S7. never moves: shape / text block · x 42%–62%, y 78%–82% · #80645b · [crop](shots/shot_012_st_07.jpg)
- S8. never moves: shape / text block · x 53%–74%, y 78%–100% · #060509 · [crop](shots/shot_012_st_08.jpg)
- Continuous layer: 2% of the frame moves through the whole shot (x 9%–91%, y 56%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 14.50–14.83s · bottom (x 29%–51%, y 99%–100%) · disappears, ease-in-out · #4f3a35 · [crop](shots/shot_012_el_01.jpg)
2. 15.23–15.30s · top (x 2%–100%, y 10%–40%) · changes, instant · #fdfdfd · text “Fabrizio Romano / @FabrizioRomano / * Understand Al Hilal sent an official bid to Leo Messi: salary worth” · [crop](shots/shot_012_el_02.jpg)

**Motion #13 15.3–16.6s (wipe in) · 4 events**

- Ground #201e23; other main colours #f7faf9 #0b0b0f #57403b #8e6554; drawn layer #fcfbf8 #7f5b50 #d8a496
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 40%–100%, y 11%–16% · #fdfdfd · text “Understand Al Hilal sent an official bid to Leo Messi:” · [crop](shots/shot_013_st_01.jpg)
- S2. never moves: shape / text block · x 4%–7%, y 14%–16% · #fdfdfd · [crop](shots/shot_013_st_02.jpg)
- S3. never moves: shape / text block · x 4%–100%, y 20%–31% · #fdfdfd · text “more than 400m/year. /  Leo's absolute priority: continue in Europe.. /  Barcelona, waiting on FFP to send bid and open talks” · [crop](shots/shot_013_st_03.jpg)
- S4. never moves: horizontal line · x 4%–100%, y 34%–36% · #fdfdfd · text “ Barcelona, waiting on FFP to send bid and open talks / D PSG bid, not accepted at this stage as Messi wanted. /  Barcelona, waiting on FFP to send bid and open talks.” · [crop](shots/shot_013_st_04.jpg)
- S5. never moves: shape / text block · x 0%–100%, y 48%–100% · #835e4c · text “$450M per year / to play” · [crop](shots/shot_013_st_05.jpg)
- S6. never moves: shape / text block · x 64%–71%, y 72%–77% · #050305 · [crop](shots/shot_013_st_06.jpg)
- S7. never moves: shape / text block · x 73%–78%, y 84%–88% · #0c0a0d · [crop](shots/shot_013_st_07.jpg)
- S8. never moves: shape / text block · x 65%–78%, y 97%–100% · #06060a · [crop](shots/shot_013_st_08.jpg)
- [crop L1](shots/shot_013_ly_01.jpg) [crop L2](shots/shot_013_ly_02.jpg) · Continuous layer: 28% of the frame moves through the whole shot (x 0%–100%, y 8%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 15.42–15.55s · top (x 33%–100%, y 9%–13%) · disappears, moves leftward, instant · #1a1f27 · [crop](shots/shot_013_el_01.jpg)
2. 15.42–15.55s · top left (x 2%–40%, y 9%–19%) · changes, moves leftward, instant · #e2dfe0 · text “Fabrizio Romano / @FabrizioRomano / more than 400m/year.” · [crop](shots/shot_013_el_02.jpg)
3. 15.42–15.48s · top right (x 49%–100%, y 19%–20%) · disappears, instant · #9d9d9d · text “Understand Al Hilal sent an official bid to Leo Messi:” · [crop](shots/shot_013_el_03.jpg)
4. 15.42–15.55s · top (x 2%–100%, y 22%–41%) · changes, moves rightward, instant · #fdfdfd · text “more than 400m/year. /  Leo's absolute priority: continue in Europe.. /  Barcelona, waiting on FFP to send bid and open talks” · [crop](shots/shot_013_el_04.jpg)

**Motion #25 28.6–29.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #49 69.2–70.6s (blur in) · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #52 73.0–74.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #53 74.7–76.4s · 3 events**

- Ground #e3e8eb; other main colours #0b0b0f #aab1c3 #5e4941 #09679d; drawn layer #e4e7f0 #190e0e #d29878 #ffefb0
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 16%–100%, y 0%–6% · #006196 · text “rlotte FC vs.Inter Miami CF / More Info / of America Stadium, Charlotte, NC” · [crop](shots/shot_053_st_01.jpg)
- S2. never moves: shape / text block · x 0%–100%, y 9%–48% · #e5e9f2 · text “NORTHGATE / GRAHAM STREET / $10,000.00” · [crop](shots/shot_053_st_02.jpg)
- S3. never moves: shape / text block · x 64%–71%, y 18%–20% · #dddddf · [crop](shots/shot_053_st_03.jpg)
- S4. never moves: shape / text block · x 71%–78%, y 21%–34% · #dedede · text “52 / 528 / 30” · [crop](shots/shot_053_st_04.jpg)
- S5. never moves: shape / text block · x 40%–60%, y 22%–31% · #198d44 · [crop](shots/shot_053_st_05.jpg)
- S6. never moves: shape / text block · x 62%–69%, y 24%–31% · #9ec3eb · [crop](shots/shot_053_st_06.jpg)
- S7. never moves: shape / text block · x 0%–100%, y 49%–100% · #0c0a0c · text “the minute / was announced.” · [crop](shots/shot_053_st_07.jpg)
- S8. never moves: shape / text block · x 60%–67%, y 56%–60% · #0a090a · [crop](shots/shot_053_st_08.jpg)
- [crop L1](shots/shot_053_ly_01.jpg) [crop L2](shots/shot_053_ly_02.jpg) · Continuous layer: 31% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 74.77–74.97s · top (x 2%–100%, y 8%–9%) · disappears, linear · #8db4c8 · text “of America Stadium, Charlotte, NC” · [crop](shots/shot_053_el_01.jpg)
2. 74.77–75.17s · middle (x 0%–100%, y 48%–54%) · changes, moves rightward, linear · #e1e5ec · text “the minute / was announced.” · [crop](shots/shot_053_el_02.jpg)
3. 74.77–76.03s · bottom right (x 67%–100%, y 78%–100%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #0d0b10 · [crop](shots/shot_053_el_03.jpg)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 2.4–3.5s 1 shot
- 7.2–9.0s 1 shot
- 20.2–22.3s 1 shot
- 23.6–26.7s 5 shots
- 29.9–33.5s 4 shots
- 36.6–38.8s 1 shot
- 58.9–63.4s 1 shot
- 66.7–69.2s 2 shots

### Real material in the picture (the original files are needed)

40 shots, 55.89s (64%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #5, #10, #11, #15, #18, #24, #30, #33, #36, #39, #41, #43, #45, #46, #50, #54, #55, #61–#63, 31.1s in all
- **clip from a film / series** (whole frame): shots #2, #6, #17, #19–#23, #26–#29, #32, #44, #47, #48, 20.9s in all
- **UI screenshot** (whole frame): shots #12, #13, #53, 3.9s in all
- **screen recording** (part of the frame x1% y7% w99% h36%): shots #13, 1.3s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 22 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #5 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #10 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #11 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #15 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #18 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #24 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #30 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #31 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | voice first, then drive |
| #33 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #36 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #39 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #41 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #43 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #45 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #46 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #50 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #54 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #55 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #61 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #62 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #63 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **voice first, then drive**: Speaking: make the voice with its delivery first (TTS with tone tags only where the emotion turns, or a real recording), then drive mouth and face from that audio (Kling Avatar, OmniHuman); with a video model that makes sound itself, put the line and its delivery in the prompt together

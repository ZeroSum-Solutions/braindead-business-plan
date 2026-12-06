# How this video was made: video.mp4

**In one line**: Split-screen AI-tool tutorial: a polished AI casino result plays in the top two thirds, the creator sits in a rounded webcam card at the bottom and then walks through the tool step by step.
**How it was made**: Mixed production: code / template render 43% + AI-generated video 41% + screen recording / screenshot 16%

- 0:44 · vertical 9:16 · 7 shots, 6.4s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 7 shots + user corrections
- ⚠️ 4 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0 s: the frame opens on the finished AI result (casino scene) with 'Start Frame / End Frame' cards and an edit timeline over it; he points up at it with both index fingers. No spoken words until about
- 0-15 s result-first montage: Kling-style first/last-frame morphs (poker table, chip, roulette, dice, 'Artlist AI Toolkit' dice) prove the payoff before any instruction
- Webcam card fixed at the bottom for all 44.6 s: face stays on screen while the top panel changes about every 1.5 s
- 29-44 s UI is redrawn as clean motion-graphic cards on black (buttons, cursor, model pill), not raw screen recording
- 33-35 s lead magnet: a PDF of the prompts is promised and shown

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | code / template render 3 shots (43%), AI-generated video 1 shot (41%), screen recording / screenshot 3 shots (16%); includes real material in 3 shots (16%) | AI in 2 generations; screen recording / motion graphics in code |
| **Packaging** | 21 subtitle lines (middle/top, up to 1 rows): white text, black outline, line height 1.6%; entrance: hard in×9, scale pop×5, slide in×3, fade in×1, type-on×1; text label ×9: "End Frame", "4", "18", "37", "215", "17" …; counter ×3: "25", "31", "24"; Stickers / GIFs: static sticker / image ×5; SFX hits on: subtitle in ×4, text label in ×1, cut ×1 | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | music (144 BPM, to confirm), 7 distinct effects (10 hits) | music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–18.1s | #1 | grab attention | Show the finished AI result first, before any instruction |
| 18.1–20.2s | #2 | set the scene | Name the tool and show its home page |
| 20.2–25.8s | #3–#5 | add information | Brand card, then the generate menu → Fast scroll through example outputs → Pick the image model |
| 25.8–29.0s | #6 | show evidence | Show the generated stills and the face-insert step |
| 29.0–44.5s | #7 | call to action | Offer the free prompt PDF, then show the video step |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 18.1s | grab attention: Show the finished AI result first, before an… | 0-15 s: AI casino montage (poker player, chip toss, roulette… | static (subject moves) | AI-generated video |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:18.1 · 2.1s | set the scene: Name the tool and show its home page | Artlist home page screenshot floats as a card on a purple gr… | static | screen recording / screenshot |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:20.2 · 0.4s | add information: Brand card, then the generate menu | Brief Artlist logo card then the AI Toolkit nav over an AI i… | static (subject moves) | code / template render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:20.7 · 1.8s | add information: Fast scroll through example outputs | Fast vertical scroll of an image gallery with heavy motion b… | static | screen recording / screenshot |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:22.5 · 3.3s | add information: Pick the image model | Model picker list from the tool, scaled into the top panel; … | static | screen recording / screenshot |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:25.8 · 3.2s | show evidence: Show the generated stills and the face-insert… | Generated casino image grid on black, then a Nano Banana Pro… | static | code / template render |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:29.0 · 15.5s | call to action: Offer the free prompt PDF, then show the vid… | Motion-graphic recreation of the UI on black: PDF of prompts… | static (subject moves) | code / template render |

## Cast, scenes and props

- **Visual style**: Composite: AI-generated photoreal casino video (gold, high contrast, bokeh chandeliers) over black motion-graphic UI cards, plus a natural-light webcam card.

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #1–#7

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 21 subtitle lines (middle/top, up to 1 rows): white text, black outline, line height 1.6%; entrance: hard in×9, scale pop×5, slide in×3, fade in×1, type-on×1
- text label ×9: "End Frame", "4", "18", "37", "215", "17" …
- counter ×3: "25", "31", "24"
- Stickers / GIFs: static sticker / image ×5
- SFX hits on: subtitle in ×4, text label in ×1, cut ×1

<details class="ref"><summary>text timeline (33 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–6.50s | text label | End Frame | white text, black outline, line height 2.4% (about 31px) | hard out | — |
| 1.40–2.80s | subtitle | 4 | yellow text, black outline, keywords highlighted in black, line height 3.3% (about 42px) | hard in / hard out | — |
| 2.40–3.20s | text label | 4 | yellow text, black outline, keywords highlighted in black, line height 8.0% (about 102px) | fade in / fade out | — |
| 2.80–4.60s | subtitle | 4 | yellow text, black outline, keywords highlighted in black, line height 2.7% (about 35px) | hard in / hard out | — |
| 6.00–6.10s | text label | 18 | black text, line height 1.3% (about 17px) | hard in / hard out | — |
| 6.00–6.10s | text label | 37 | brown text, line height 1.0% (about 13px) | hard in / hard out | — |
| 7.00–7.10s | counter | 25 | orange text, keywords highlighted in black, line height 4.6% (about 59px) | hard in / hard out | — |
| 7.00–7.10s | counter | 31 | orange text, keywords highlighted in black, line height 6.0% (about 77px) | hard in / hard out | — |
| 7.00–7.10s | counter | 24 | brown text, orange box, keywords highlighted in black, line height 5.5% (about 70px) | hard in / hard out | — |
| 10.00–10.10s | text label | 215 | yellow text, brown outline, keywords highlighted in brown, line height 22.1% (about 283px) | hard in / hard out | — |
| 10.50–10.60s | text label | 17 | orange text, black box, line height 21.9% (about 281px) | hard in / hard out | — |
| 14.50–17.90s | text label | Artlist | yellow text, keywords highlighted in black, line height 8.1% (about 103px) | hard in / hard out (bounces / changes colour midway) | pop |
| 14.50–17.60s | text label | Toolkit | yellow text, keywords highlighted in yellow, line height 5.8% (about 74px) | hard in / hard out | — |
| 18.00–19.10s | subtitle | Artlist | yellow text, keywords highlighted in purple, line height 3.2% (about 41px) | slide in / hard out | whoosh |
| 18.00–18.10s | text label | What would you ke to create today+ | grey text, keywords highlighted in white, line height 1.4% (about 18px) | hard in / hard out | — |
| 18.00–19.10s | subtitle | ADYERSITA | white text, line height 1.6% (about 20px) | hard in / hard out | — |
| 18.20–19.10s | subtitle | KOLK | black text, white outline, bold, line height 0.8% (about 10px) | hard in / hard out | — |
| 18.50–18.60s | subtitle | What would you ke to create today+ | white text, line height 1.4% (about 18px) | hard in / hard out | — |
| 21.40–22.60s | subtitle · follows an object | Nano Banana Pro | white text, black outline, line height 1.9% (about 25px) | hard in / hard out | — |
| 22.50–22.60s | subtitle | Multi-Image Input | white text, black outline, line height 1.8% (about 23px) | hard in / hard out | other |
| 23.50–25.80s | subtitle | Video | white text, line height 1.9% (about 24px) | slide in / hard out | — |
| 23.50–25.80s | subtitle | From100 | white text, black outline, line height 1.6% (about 20px) | hard in / hard out | — |
| 25.00–25.10s | subtitle | e | white text, black outline, line height 1.3% (about 17px) | hard in / hard out | pop |
| 32.50–34.00s | subtitle | Workflow Overview: | white text, black outline, line height 1.9% (about 24px) | fade in / hard out | pop |
| 32.50–34.00s | subtitle | Endfran | white text, black outline, line height 1.1% (about 14px) | type-on / shrink out | — |
| 32.50–34.00s | subtitle | Freatfs | white text, line height 0.8% (about 10px) | slide in / shrink out | — |
| 32.50–33.60s | subtitle | firstEr | white text, black outline, line height 0.9% (about 11px) | pop / hard out | — |
| 33.00–33.60s | subtitle | Al Toolkit | yellow text, line height 2.6% (about 34px) | pop / hard out | — |
| 34.00–35.80s | subtitle | riestfrome | white text, line height 1.3% (about 17px) | pop / hard out | — |
| 34.00–35.80s | subtitle | Endframe | white text, black outline, line height 1.1% (about 14px) | pop / hard out | — |
| 34.00–35.10s | subtitle | Festfr | white text, black outline, line height 0.8% (about 10px) | — | — |
| 34.00–35.80s | subtitle | Join GonHQ for more in-depth workflows! | black text, yellow box, keywords highlighted in yellow, line height 1.6% (about 20px) | pop / hard out | — |
| 35.50–35.60s | subtitle | Festrr | white text, line height 0.8% (about 10px) | — | — |

</details>

**Stickers / GIFs / picture-in-picture**

| Time | Kind | Position | Motion | Confidence | Crop |
|---|---|---|---|---|---|
| 0.10–2.50s | static sticker / image | x10% y57% w80% h11% | static | medium | ![sticker_01](packaging/sticker_01.jpg) |
| 1.60–5.00s | static sticker / image | x15% y74% w10% h20% | static | medium | ![sticker_02](packaging/sticker_02.jpg) |
| 3.10–6.00s | static sticker / image | x10% y57% w80% h11% | static | medium | ![sticker_03](packaging/sticker_03.jpg) |
| 5.10–6.50s | static sticker / image | x15% y14% w30% h9% | static | medium | ![sticker_04](packaging/sticker_04.jpg) |
| 10.10–12.50s | static sticker / image | x15% y74% w10% h20% | static | medium | ![sticker_05](packaging/sticker_05.jpg) |
- 1 more things that pop up in the picture were not counted as stickers (elements appear on their own in 3D / animation / layout shots)

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`; find matching stickers and GIFs in an asset library

## Sound

**Voice**

- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Music**

- Tempo: 144 BPM; F major; ending: ends before the video
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (10 hits, 7 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | ding | 4 | 3.8s, 20.5s, 23.1s, 27.2s | cut |
| F2 | [listen](sfx/sfx_02.wav) | pop | 1 | 14.4s | text label "Artlist" appears |
| F3 | [listen](sfx/sfx_03.wav) | whoosh | 1 | 17.9s | subtitle "Artlist" appears |
| F4 | [listen](sfx/sfx_04.wav) | other | 1 | 22.6s | subtitle "Multi-Image Inpu" appears |
| F5 | [listen](sfx/sfx_05.wav) | pop | 1 | 24.9s | subtitle "e" appears |
| F6 | [listen](sfx/sfx_06.wav) | whoosh | 1 | 28.4s | — |
| F7 | [listen](sfx/sfx_07.wav) | pop | 1 | 32.6s | subtitle "Workflow Overvie" appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -13.4 dBFS, peak -0.4 dBFS
- sound runs across cuts, laid in post as one bed (background changes 3.9dB at cuts vs 3.0dB within shots)
- Voice on 3% of the duration, pitch about 154.2Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: Rourke Heath talks to camera in the webcam card from about 15 s; mouth shapes change in sync with speech at 16-18 s (10 fps crop). 0-15 s he only reacts silently (hand on chin, mouth closed at 5-7 s) 
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 71.8/287.1 BPM; music on 46% of the duration (0.0–35.0s); section changes at 5.0s, 15.0s; 0% of cuts land on a beat (chance: about 15%)
- Music source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #3 (20.2–20.7s): photo / image: real material or generated, to confirm
- Shot #6 (25.8–29.0s): photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 41% of the time is a AI visual short / montage; its steps are included.

1. **Write the content**: write yours in the same 5 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot) needs the original files, listed under “What to prepare”
3. **Generate**: 2 calls (18 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
6. **Edit**: follow the order and lengths in the shot list; the original has 7 shots at 6.4s each; 3 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 144 BPM, F major)
9. **Sound effects**: 10; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #2, #4, #5, 7.2s in all

### AI generation

**2 generations, 18 s in total**

> ⚠️ G1: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–18.1s | generate 10s, trim to 9.1s (2 calls) | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture
- Packaging: the text label, subtitle, counter, sticker on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (1)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |

- **#1 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the lower middle of the frame. 0-15 s: AI casino montage (poker player, chip toss, roulette, dice, gold 'Artlist AI Toolkit' dice) with Start/End frame cards and an edit timeline overlaid; presenter in a rounded webcam card at the bottom points up and reacts silently

</details>

<details><summary>G1 · shots #1 · 18.1s</summary>

- reference images: source frames of shots #1 (subtitles erased)
- Acting #1 (key): curious (medium) · looks at camera, smiles, then hand on chin (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] 0-15 s: AI casino montage (poker player, chip toss, roulette, dice, gold 'Artlist AI Toolkit' dice) with Start/End frame cards and an edit timeline overlaid; presenter in a rounded webcam card at the bottom points up and reacts silently.Acting (moderate, not exaggerated): points up with both index fingers, then rests his chin on his hand while watching (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>Prompt guides for MiniMax H3 / H3 Max</summary>

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md

</details>

### Code build

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #2–#7 (18.1–44.5s); #2, #4, #5 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #2 | 18.1–20.2s | data chart | Artlist home page screenshot floats as a card on a purple gradient; webcam card below, presenter talking. | static | blue, white, orange | Artlist |
| #3 | 20.2–20.7s | vector shapes | Brief Artlist logo card then the AI Toolkit nav over an AI image collage. | static frame, elements move inside it | white, orange, blue | — |
| #4 | 20.7–22.5s | data chart | Fast vertical scroll of an image gallery with heavy motion blur, prompt box visible; webcam card below. | static | white, orange, blue | Describe the image you want to create / Vidco / Video |
| #5 | 22.5–25.8s | data chart | Model picker list from the tool, scaled into the top panel; presenter explains below. | static | white, blue, orange | Multi-lmage Input / 2K / Video / Imagen4.0Ultra / From200 / Maximum photorealism with 2K,print-ready image quality by |
| #6 | 25.8–29.0s | vector shapes | Generated casino image grid on black, then a Nano Banana Pro card with his face photo being added. | static | orange, white | Nano Banana Pro / Home / Al Toolkit / Stock Catalog / Artlist Original 1.0 |
| #7 | 29.0–44.5s | UI / document | Motion-graphic recreation of the UI on black: PDF of prompts, image/video toggle clicked by a cursor icon, Kling 2.5 Turbo Pro first/last frame pair, then the resulting AI clip; webcam card below. | static frame, elements move inside it | ground #000100 · #d0b97c #262424 #646459 #4d4335 · drawn #d1b277 #8e8575 #535543 #d9e3e2 | Home / Al Toolkit / Stock Catalog / GenHQ / Artlist / LestFrame |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #3 | 20.2–20.7s | #594659 | #bfbaf5, centre (0.32, 0.62), radius 0.40 | #b6a879 #19122b #d4dae1 | 609 | 0.03 0.14 0.98 0.97 | — |
| scene_02 | #6 | 25.8–29.0s | #000000 | #cdab76, centre (0.53, 0.78), radius 0.41 | #bda57f #5c694d #e1e8e2 | 406 | 0.13 0.14 0.97 0.98 | near still |
| scene_03 | #7 | 29.0–44.5s | #000000 | #c9b07b, centre (0.46, 0.89), radius 0.29 | #ae9c84 #595958 #e1edf2 | 139 | 0.15 0.13 0.88 0.99 | zoom in 2%/s |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #2 18.1–20.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #3 20.2–20.7s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #4 20.7–22.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #5 22.5–25.8s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #6 25.8–29.0s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #7 29.0–44.5s · 12 events</summary>

![#7 29.0–44.5s](shots/shot_007_strip.jpg)

- Ground #000100; other main colours #d0b97c #262424 #646459 #4d4335; drawn layer #d1b277 #8e8575 #535543 #d9e3e2
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#7 29.0–44.5s](shots/shot_007_elements.jpg)

- [crop L1](shots/shot_007_ly_01.jpg) [crop L2](shots/shot_007_ly_02.jpg) · Continuous layer: 32% of the frame moves through the whole shot (x 18%–82%, y 20%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 29.13–40.60s · middle (x 42%–58%, y 39%–46%) · changes, moves upward, ease-out · #222823 · text “Hers are the video prompts wo used,sa you can recrecte / the somestyle otshots and workfiow for yourselt: / Hereare thovidea prompts we used.soyou can recreate” · [crop](shots/shot_007_el_01.jpg)
2. 29.80–40.20s · middle right (x 80%–91%, y 19%–73%) · appears, slides downward, ease-out · #5f6e51 · [crop](shots/shot_007_el_02.jpg)
3. 29.80–38.60s · middle left (x 9%–22%, y 19%–73%) · changes, moves downward, ease-out · #000000 · [crop](shots/shot_007_el_03.jpg)
4. 31.60–33.40s · bottom right (x 91%–100%, y 82%–100%) · changes, ease-in-out · #000000 · [crop](shots/shot_007_el_04.jpg)
5. 38.27–38.67s · middle right (x 91%–100%, y 24%–55%) · changes, moves downward, linear · #000000 · [crop](shots/shot_007_el_05.jpg)
6. 38.40–38.67s · middle left (x 0%–9%, y 34%–70%) · changes, moves downward, linear · #000000 · [crop](shots/shot_007_el_06.jpg)
7. 40.27–40.60s · top (x 31%–69%, y 28%–31%) · appears, slides rightward, linear · #9e7c47 · text “Workflow Overview:” · [crop](shots/shot_007_el_07.jpg)
8. 40.47–41.40s · bottom right (x 73%–87%, y 85%–99%) · changes, moves upward, ease-in-out · #5b5a51 · [crop](shots/shot_007_el_08.jpg)
9. 41.07–42.53s · bottom (x 13%–53%, y 71%–100%) · changes, moves leftward, ease-in-out · #bb9664 · [crop](shots/shot_007_el_09.jpg)
10. 43.00–44.47s · middle right (x 53%–82%, y 56%–67%) · changes, linear · #463d23 · [crop](shots/shot_007_el_10.jpg)
11. 44.13–44.47s · middle (x 18%–82%, y 29%–44%) · changes, moves rightward, ease-in-out · #7e8256 · text “Workflow Overview: / Hers are the video prompts wo used,sa you can recrecte / the somestyle otshots and workfiow for yourselt:” · [crop](shots/shot_007_el_11.jpg)
12. 44.20–44.47s · top (x 20%–69%, y 12%–21%) · changes, moves rightward, ease-in-out · #2f2c19 · text “Home / Al Toolkit / GenHQ” · [crop](shots/shot_007_el_12.jpg)

</details>

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Rourke Heath | curious (medium) ★key | looks at camera, smiles, then hand on chin | points up with both index fingers at 0-1 s, then rests chin on hand | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change

### Edit

- Cut in the order and lengths of the shot list
- Approach: Split screen: top panel of AI video and motion-graphic UI cards, bottom webcam card; morph transitions between AI clips; no burned-in subtitles
- Rhythm: 6.4s per shot; transitions cut×3, jump cut×3

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:18.100 · AI-generated video + code / editor overlays (subtitles, text labels, title, static sticker)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: 0-15 s: AI casino montage (poker player, chip toss, roulette, dice, gold 'Artlist AI Toolkit' dice) with Start/End frame cards and an edit timeline overlaid; presenter in a rounded webcam card at the bottom points up and reacts silently.
- Acting: curious (medium) · looks at camera, smiles, then hand on chin
- Framing / light: medium shot; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text on objects in the scene (not subtitles): AI, Artlist, GPT Image 15
- Text track (subtitle/middle): 4 / 215 / AI / Featured At rmodets
- Text track (subtitle/middle): 37 / 18 / 17 / At bnage
- Text track (subtitle/middle): Arllel / Toolkit / ADYERSITA
- Text track (subtitle/middle): AI / Artlist / GPT Image 15 / ng26Pro
- [AI assistant review] Gold casino scenes morph into each other (chip, roulette ball, dice) with AI first/last-frame transitions; no physical camera cut
- [AI assistant review] Start Frame / End Frame thumbnails and a coloured edit timeline sit on top as composited cards
- [AI assistant review] Webcam card of the presenter composited at the bottom throughout

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI casino montage with first/last-frame morphs; webcam card overlaid
  - Low-light shot: 19% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 281 colours, 10% flat blocks
  - Duplicate frames follow a 24→30 pattern (19%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#2 00:18.100–00:20.233 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Artlist home page screenshot floats as a card on a purple gradient; webcam card below, presenter talking.
- Text track (text in the picture/middle): What would you ke to create today+ / At bnage / Al Video
- Text track (text in the picture/middle): Featured At rmodets / Home / Al Toolkit / Stock Catalog
- Text track (text in the picture/middle): GPT mage 15 / ng26Pro / G Nano Banana Pro / Sora2Pro
- Text track (text in the picture/middle): KOLK / ADVERSITS / 7 / Al Video
- [AI assistant review] Real Artlist web UI with thumbnails inside a floating card
- [AI assistant review] Purple brand gradient background behind the card (added in edit)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: real Artlist UI screenshots in a card
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 346 colours, 17% flat blocks
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#3 00:20.233–00:20.667 · code / template render</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Brief Artlist logo card then the AI Toolkit nav over an AI image collage.
- [AI assistant review] Yellow Artlist wordmark on purple gradient, then UI nav pill over a collage of AI images

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: UI and AI stills redrawn as motion-graphic cards on black
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 473 colours, 20% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#4 00:20.667–00:22.500 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Fast vertical scroll of an image gallery with heavy motion blur, prompt box visible; webcam card below.
- Text track (text in the picture/middle): Video / Generate image
- Text track (text in the picture/middle): Kling 2.6 Pro / Auto Ratio / 5sec / 4
- Text track (text in the picture/middle): Describe the image you want to create
- Text track (text in the picture/top): Vidco / Video
- [AI assistant review] Motion-blurred scroll through a grid of generated images
- [AI assistant review] UI prompt box at bottom

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: real Artlist UI screenshots in a card
  - Low-light shot: 23% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.27, 305 colours, 15% flat blocks
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#5 00:22.500–00:25.767 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Model picker list from the tool, scaled into the top panel; presenter explains below.
- Text on objects in the scene (not subtitles): reno
- Text track (text in the picture/bottom): Phot / High / m / rend
- Text track (text in the picture/bottom): High / Mu / A
- Text track (text in the picture/middle): Kling O1 Image / From80 / control / Home
- Text track (text in the picture/middle): Multi-Image Input / Video / Models
- [AI assistant review] Readable model list: Artlist Original 1.0, Nano Banana, Imagen 4.0 Ultra, Kling O1 Image, with prices

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: real Artlist UI screenshots in a card
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 12 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.20, 274 colours, 21% flat blocks
  - Duplicate frames follow a 24→30 pattern (18%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#6 00:25.767–00:29.000 · code / template render</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Generated casino image grid on black, then a Nano Banana Pro card with his face photo being added.
- Text track (text in the picture/middle): Nano Banana Pro
- Text track (text in the picture/top): Home / Al Toolkit / Stock Catalog
- Text track (text in the picture/top): Artlist Original 1.0
- [AI assistant review] Grid of AI casino stills under an 'Artlist Original 1.0' label laid out as cards
- [AI assistant review] 'Nano Banana Pro' card with the presenter's own face photo and a green plus

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: UI and AI stills redrawn as motion-graphic cards on black
  - Duplicate frames follow a 24→30 pattern (18%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#7 00:29.000–00:44.533 · code / template render</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Motion-graphic recreation of the UI on black: PDF of prompts, image/video toggle clicked by a cursor icon, Kling 2.5 Turbo Pro first/last frame pair, then the resulting AI clip; webcam card below.
- Text on objects in the scene (not subtitles): Al Toolkit, Endfrome
- Text track (text in the picture/middle): 4 / Join GonHQ for more in-depth workflows! / Join GonHQ for moro in-depth workflows!
- Text track (text in the picture/middle): 4 / Workflow Overview: / featfrar / fkatfre
- Text track (text in the picture/middle): Hers are the video prompts wo used,sa yo / the somestyle otshots and workfiow for y / Hereare thovidea prompts we used.soyou c / Endframe
- Text track (text in the picture/middle): taetire / firstEr / Endfr / fieetfrs
- [AI assistant review] Clean redrawn UI on black: image/video toggle with a hand cursor, 'Kling 2.5 Turbo Pro' pill, two frame thumbnails with a swap arrow
- [AI assistant review] PDF document mock-up with 'Artlist AI Toolkit' header
- [AI assistant review] AI casino clip plays under the frame pair at 41-44 s

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: UI and AI stills redrawn as motion-graphic cards on black
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

### Metadata clues

- Encoder: `Lavf63.16.100`
- platform: YouTube

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video

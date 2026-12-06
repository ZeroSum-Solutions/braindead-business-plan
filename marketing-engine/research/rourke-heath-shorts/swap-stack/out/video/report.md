# How this video was made: video.mp4

**In one line**: Before/after stack: an AI-swapped version of one handheld take plays on top and the 'Original' below, under a fixed two-line header; then a short webcam-card walkthrough of the tool.
**How it was made**: Mixed production: AI-generated video 79% + screen recording / screenshot 21%

- 0:39 · vertical 9:16 · 5 shots, 7.8s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 5 shots + user corrections
- ⚠️ 1 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0 s: header 'Higgsfield GENJUTSU / Infinite Content Era' over two stacked panels: top a woman holding a glowing green jar in a kitchen, bottom 'Original' of him holding a plain glass jar in the same k
- 0-26.6 s the whole proof is one continuous original take; only the AI panel changes character and location every 3-8 s (woman, suited man, office, fur-coat viking, phone close-up)
- 5.2-5.7 s the swap is marked by a neon-green glow over the subject before the new character appears
- 27-35 s webcam card plus blurred, enlarged UI cards for the how-to: no full screen recording
- 35-39 s 'Change character' / 'Change location' wipe comparison with a yellow wipe line as the closing proof

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | AI-generated video 4 shots (79%), screen recording / screenshot 1 shot (21%); includes real material in 1 shot (21%) | AI in 4 generations; screen recording / motion graphics in code |
| **Packaging** | styled text ×2 (large size, yellow fill, multi-colour / gradient, tilted): "Change charact", "VANS"; text label ×29 (1 of them follow an object): "2a Higgsfield ", "Original", "RUTRION.", "STANDARDE", "VHEY", "PROTEIN" …; SFX hits on: text label in ×1 | export `packaging/overlays.ass` for timeline alignment |
| **Sound** | voice（human recording）, 5 distinct effects (7 hits) | voice: record it yourself; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–9.0s | #1 | grab attention | Show the swap result next to the original on frame 1 |
| 9.0–26.6s | #2, #3 | show evidence | Same take, new character and new location → Keep stacking swaps to show range |
| 26.6–35.0s | #4 | add information | Show the tool steps |
| 35.0–39.3s | #5 | deliver the conclusion | Closing wipe comparison names the two features |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 9.0s | grab attention: Show the swap result next to the original on… | Stacked comparison under the 'Higgsfield GENJUTSU / Infinite… | static (subject moves) | AI-generated video |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:09.0 · 7.6s | show evidence: Same take, new character and new location | AI panel moves the suited character into a crowded trading-f… | static (subject moves) | AI-generated video |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:16.6 · 10.0s | show evidence: Keep stacking swaps to show range | Further swaps: fur-coat character in the same room, then a p… | handheld shake | AI-generated video |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:26.6 · 8.4s | add information: Show the tool steps | Rounded webcam card at the bottom, tool UI panels scaled up … | smooth move | screen recording / screenshot |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:35.0 · 4.3s | deliver the conclusion: Closing wipe comparison names the tw… | Wipe before/after of the original and AI version with yellow… | static (subject moves) | AI-generated video |

## Cast, scenes and props

- **Visual style**: Photoreal AI video-to-video swaps over phone footage, black frame, white/green sans header.

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #2–#5

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- styled text ×2 (large size, yellow fill, multi-colour / gradient, tilted): "Change charact", "VANS"
- text label ×29 (1 of them follow an object): "2a Higgsfield ", "Original", "RUTRION.", "STANDARDE", "VHEY", "PROTEIN" …
- SFX hits on: text label in ×1

<details class="ref"><summary>text timeline (31 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–26.60s | text label | 2a Higgsfield GENJUTSU ⏎ Infinite Conten | white text, keywords highlighted in green, line height 4.1% (about 78px) | hard out | — |
| 0.00–19.50s | text label | Original | white text, line height 3.1% (about 60px) | hard out | — |
| 2.00–2.10s | text label | RUTRION. | black text, keywords highlighted in grey, line height 3.0% (about 57px) | hard in / hard out | — |
| 2.00–2.10s | text label | STANDARDE | grey text, line height 1.6% (about 30px) | hard in / hard out | — |
| 2.00–2.10s | text label | VHEY | black text, keywords highlighted in grey, line height 2.7% (about 52px) | hard in / hard out | — |
| 2.00–2.10s | text label | PROTEIN | white text, line height 2.3% (about 45px) | hard in / hard out | — |
| 2.00–3.10s | text label · follows an object | 24gE=- | white text, grey outline, black box, keywords highlighted in white, bold, line height 1.5% (about 28px) | type-on / hard out (bounces / changes colour midway) | — |
| 2.50–2.60s | text label | WHEY | white text, black outline, line height 2.1% (about 41px) | hard in / hard out | — |
| 2.50–2.60s | text label | PROTEIN | white text, gradient, line height 2.3% (about 45px) | hard in / hard out | — |
| 2.50–2.60s | text label | 24 | grey text, grey outline, keywords highlighted in white, line height 1.6% (about 30px) | hard in / hard out | — |
| 2.50–2.60s | text label | 7 | red text, red outline, line height 1.9% (about 36px) | hard in / hard out | — |
| 2.50–2.60s | text label | SM | yellow text, line height 1.9% (about 37px) | hard in / hard out | — |
| 3.00–3.10s | text label | NETRYION | black text, line height 2.5% (about 48px) | hard in / hard out | — |
| 3.00–3.10s | text label | ON | white text, line height 2.6% (about 50px) | hard in / hard out | — |
| 3.00–3.10s | text label | GOLD STANDARDE | grey text, gradient, line height 2.2% (about 42px) | hard in / hard out | — |
| 3.00–3.10s | text label | WHEY ⏎ PROTEIN | white text, gradient, keywords highlighted in grey, line height 2.4% (about 47px) | hard in / hard out | — |
| 3.00–3.10s | text label | VANS | yellow text, line height 3.0% (about 57px) | hard in / hard out | — |
| 14.00–14.10s | text label | VANS | brown text, grey box, line height 2.4% (about 46px) | hard in / hard out | — |
| 14.00–14.10s | text label | cunstom classuc | brown text, line height 1.8% (about 35px) | hard in / hard out | — |
| 15.50–15.70s | text label | VANS | orange text, yellow outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 21.00–26.30s | text label | Original | white text, line height 3.2% (about 61px) | fade in / hard out | — |
| 21.50–21.60s | text label | VANS | yellow text, orange box, line height 4.5% (about 87px) | hard in / hard out | whoosh |
| 21.50–21.60s | text label | antom clawic | yellow text, white box, line height 4.2% (about 81px) | hard in / hard out | — |
| 26.30–26.60s | text label | JOENJUTBU | grey text, keywords highlighted in white, line height 3.6% (about 69px) | hard in / hard out | — |
| 26.40–26.60s | text label | HHOARFIELI | grey text, line height 3.3% (about 63px) | fade in / hard out | — |
| 35.00–39.30s | styled text | Change character | yellow text, keywords highlighted in white, line height 5.2% (about 100px) | hard in | — |
| 35.00–35.10s | text label | SN | yellow text, line height 3.3% (about 63px) | hard in / hard out | — |
| 35.50–37.10s | text label | VANS | yellow text, line height 3.8% (about 72px) | fade in (bounces / changes colour midway) | — |
| 38.00–38.10s | text label | SN | yellow text, line height 2.7% (about 52px) | hard in / hard out | — |
| 38.40–39.10s | styled text | VANS | yellow text, grey outline, line height 3.8% (about 73px) | hard in | — |
| 39.00–39.10s | text label | classio | grey text, line height 1.6% (about 31px) | hard in / hard out | — |

</details>

- Remake: styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Sound effects** (7 hits, 5 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | ding | 2 | 5.2s, 34.8s | — |
| F2 | [listen](sfx/sfx_02.wav) | whoosh | 1 | 21.3s | text label "VANS" appears |
| F3 | [listen](sfx/sfx_03.wav) | ding | 2 | 27.7s, 33.1s | — |
| F4 | [listen](sfx/sfx_04.wav) | ding | 1 | 29.8s | — |
| F5 | [listen](sfx/sfx_05.wav) | pop | 1 | 31.6s | — |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -15.4 dBFS, peak -0.0 dBFS
- sound runs across cuts, laid in post as one bed (background changes 6.0dB at cuts vs 4.9dB within shots)
- Voice on 58% of the duration, pitch about 162.1Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: His own voice: in the bottom 'Original' panel he speaks with a clip-on mic and the AI panel above repeats the same mouth movements; from about 27 s he talks to camera in a rounded webcam card, mouth s
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a AI visual short / montage. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 4 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot) needs the original files, listed under “What to prepare”
3. **Generate**: 4 calls (31 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
6. **Voice**: the original is human recording; record it yourself or use TTS; delivery per “Acting and emotion”
7. **Edit**: follow the order and lengths in the shot list; the original has 5 shots at 7.8s each; 1 transitions under “Edit”
8. **Subtitles and styled text**: timing and style under “Packaging layer”
9. **Sound effects**: 7; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #4, 8.4s in all

### AI generation

**4 generations, 31 s in total**

> ⚠️ G1, G2, G3, G4: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–9.0s | generate 10s, trim to 9.0s | reference images |
| G2 | #2 | 9.0–16.6s | 7.6s | reference images |
| G3 | #3 | 16.6–26.6s | 10.0s | reference images |
| G4 | #5 | 35.0–39.3s | generate 5s, trim to 4.3s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (4)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_003_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot003.png` |
| #5 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_005_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot005.png` |

- **#1 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper middle of the frame. Stacked comparison under the 'Higgsfield GENJUTSU / Infinite Content Era' header: AI version on top (woman in kitchen, then suited man), original take below
- **#2 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper middle of the frame. AI panel moves the suited character into a crowded trading-floor office; original take below continues
- **#3 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the upper right of the frame, camera push-in. Further swaps: fur-coat character in the same room, then a phone-to-lens close-up mirrored from the original
- **#5 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Wipe before/after of the original and AI version with yellow wipe bar and two-word labels, webcam card below

</details>

<details><summary>G1 · shots #1 · 9.0s</summary>

- reference images: source frames of shots #1 (subtitles erased)
- Acting #1 (key): excited (medium) · talks to the lens, eyebrows up (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, neutral tones, background sharp.
[Shot 1] Stacked comparison under the 'Higgsfield GENJUTSU / Infinite Content Era' header: AI version on top (woman in kitchen, then suited man), original take below.Acting (moderate, not exaggerated): holds a jar up to the lens, then gestures with both hands while talking (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #2 · 7.6s</summary>

- reference images: source frames of shots #2 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, neutral tones, background sharp.
[Shot 1] AI panel moves the suited character into a crowded trading-floor office; original take below continues. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #3 · 10.0s</summary>

- reference images: source frames of shots #3 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, neutral tones, background sharp.
[Shot 1] Further swaps: fur-coat character in the same room, then a phone-to-lens close-up mirrored from the original. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #5 · 4.3s</summary>

- reference images: source frames of shots #5 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, neutral tones, background sharp.
[Shot 1] Wipe before/after of the original and AI version with yellow wipe bar and two-word labels, webcam card below. (composition: <Picture 1>)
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

- Part 1: shots #4 (26.6–35.0s); #4 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #4 | 26.6–35.0s | data chart | Rounded webcam card at the bottom, tool UI panels scaled up above on a blurred background; cursor clicks Generate. | picture drifts up | ground #000002 · #444444 #313233 #a6947c #c3b2a7 · drawn #c2b09f #e3dedc #a9987a #565652 | HIGGSFIELDGENJUTSU |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #4 26.6–35.0s · 6 events</summary>

![#4 26.6–35.0s](shots/shot_004_strip.jpg)

- Ground #000002; other main colours #444444 #313233 #a6947c #c3b2a7; drawn layer #c2b09f #e3dedc #a9987a #565652
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#4 26.6–35.0s](shots/shot_004_elements.jpg)

- [crop L1](shots/shot_004_ly_01.jpg) [crop L2](shots/shot_004_ly_02.jpg) · Continuous layer: 50% of the frame moves through the whole shot (x 0%–93%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 26.76–27.16s · bottom (x 4%–78%, y 74%–99%) · changes, moves leftward, ease-out · #af9881 · text “1080p / 1/4 / unstom clasuc” · [crop](shots/shot_004_el_01.jpg)
2. 27.49–33.63s · middle right (x 91%–100%, y 30%–76%) · disappears, unfolds upward (draw-on / grow / wipe), ease-out · #2a2a2a · [crop](shots/shot_004_el_02.jpg)
3. 29.29–31.16s · bottom (x 4%–93%, y 65%–92%) · changes, moves rightward, ease-in-out · #9d7c65 · text “Add souree videe / 4=30 secends / Add objeet references” · [crop](shots/shot_004_el_03.jpg)
4. 31.89–32.49s · bottom (x 9%–93%, y 75%–100%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #b38676 · [crop](shots/shot_004_el_04.jpg)
5. 32.43–34.96s · top (x 0%–89%, y 0%–52%) · changes, moves leftward, ease-in-out · #fdfdfd · text “HIGGSFIELDGENJUTSU /  Motion contrel / ( Replace objeets” · [crop](shots/shot_004_el_05.jpg)
6. 33.16–34.23s · bottom (x 24%–93%, y 65%–86%) · changes, moves rightward, ease-in-out · #7e644b · text “4=30 secends / Add objeet references / Up to 30 images” · [crop](shots/shot_004_el_06.jpg)

</details>

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Rourke Heath (original) and AI | excited (medium) ★key | talks to the lens, eyebrows up | holds up a jar, gestures with both hands | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change

### Edit

- Cut in the order and lengths of the shot list
- Approach: Stacked comparison with persistent header, then webcam card under UI cards; few hard cuts
- Rhythm: 7.8s per shot; transitions cut×3, jump cut×1

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:09.009 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Stacked comparison under the 'Higgsfield GENJUTSU / Infinite Content Era' header: AI version on top (woman in kitchen, then suited man), original take below.
- Acting: excited (medium) · talks to the lens, eyebrows up
- Framing / light: medium shot; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): RUTRION., STANDARDE, VHEY, PROTEIN, 24a-, 766
- Text track (subtitle/bottom): Original / Origina
- Text track (subtitle/middle): RUTRION. / STANDARDE / VHEY / WHEY
- Text track (subtitle/middle): PROTEIN / 24a- / 766 / 24
- Text track (subtitle/middle): SM / VANS
- [AI assistant review] Top panel: same pose and room as the bottom 'Original' panel but a different person and props (woman, green glowing jar, protein tub)
- [AI assistant review] Bottom panel: real handheld phone footage labelled 'Original'
- [AI assistant review] Neon-green glow on the subject at 5.2-5.7 s marks the switch to a suited man

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI video-to-video character swap of a real take, original shown below
  - Rendered texture: 38% flat colour blocks, 95% of pixels use only 157 colours, 45% axis-aligned edges
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#2 00:09.009–00:16.650 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: AI panel moves the suited character into a crowded trading-floor office; original take below continues.
- Framing / light: medium shot; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text on objects in the scene (not subtitles): VANS, cunstom classuc
- Text track (subtitle/bottom): Original / igir
- Text track (subtitle/middle): VANS / cunstom classuc
- Text track (title/top): 2a Higgsfield GENJUTSU / Infinite Content Era / 2 Higgsfield GENJUTSU / Infinite Content Erd
- [AI assistant review] Top panel: suited man in a busy open-plan office while the bottom original stays in the living room
- [AI assistant review] Motion and framing match the original frame by frame

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI video-to-video character swap of a real take, original shown below
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#3 00:16.650–00:26.626 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Further swaps: fur-coat character in the same room, then a phone-to-lens close-up mirrored from the original.
- Framing / light: medium close-up; right of centre; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): $3,421.80, 21.80
- Text track (subtitle/bottom): Origina / Original
- Text track (text/bottom): $3,421.80
- Text track (subtitle/middle): VANS / antom clawic / HHOARFIELI / JOENJUTBU
- Text track (subtitle/middle): $3,421.80 / 21.80
- [AI assistant review] Top: bearded man in a fur coat, then a close-up with a phone; bottom original follows the same moves

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI video-to-video character swap of a real take, original shown below
  - A face covers 7% of the frame and appears in 50% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.15, 165 colours, 37% flat blocks
  - Duplicate frames follow a 24→30 pattern (18%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#4 00:26.626–00:35.001 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Rounded webcam card at the bottom, tool UI panels scaled up above on a blurred background; cursor clicks Generate.
- Text on objects in the scene (not subtitles): HIGGSFIELDGENJUTSU
- Text track (text in the picture/bottom): 1080p / 1/4 / Generate / VANS
- Text track (text in the picture/middle): HIGGSFIELDGENJUTSU /  Motion contrel / ( Replace objeets / O Motion control
- Text track (text in the picture/middle): ANY MOTION IS YOURS / Turn any treneing videe inte yeur brand' / Character, youf set:a / character, your set.
- Text track (text in the picture/middle): Add souree videe / 4=30 secends / Add objeet references / Up to 30 images
- [AI assistant review] Higgsfield GENJUTSU UI panel with 'Any motion is yours', upload slots and a yellow Generate button
- [AI assistant review] Panels sit on a blurred copy of the UI; outfit reference grid; cursor clicks Generate

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: tool UI panels
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#5 00:35.001–00:39.272 · AI-generated video + code / editor overlays (subtitles, styled text)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Wipe before/after of the original and AI version with yellow wipe bar and two-word labels, webcam card below.
- Framing / light: medium close-up; centred; key light frame right (side light); soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): VANS, custom classic, wtom classc
- Text track (subtitle/bottom): VANS / custom classic / wtom classc / nclassic
- Text track (subtitle/middle): Change character / Change location
- Text track (subtitle/middle): ANS / VANS / SN
- [AI assistant review] 'Change character' then 'Change location' label with a yellow vertical wipe line sliding across the clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI video-to-video character swap of a real take, original shown below
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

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

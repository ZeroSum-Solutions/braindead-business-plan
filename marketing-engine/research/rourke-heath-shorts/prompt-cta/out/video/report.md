# How this video was made: video.mp4

**In one line**: Three-layer stack tutorial: typed shot-script prompt on top, the AI transition result in the middle, arched webcam card at the bottom; ends on a 'Comment "AI"' keyword CTA with a prompt PDF.
**How it was made**: Mixed production: AI-generated video 48% + screen recording / screenshot 40% + code / template render 12%

- 0:52 · vertical 9:16 · 7 shots, 7.5s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 7 shots + user corrections
- ⚠️ 3 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0 s: shot-script text types on ('SHOT (00:00-00:04) - POV Walk / The Drop ... EFFECT: Handheld POV + natural camera bob + slow motion release'), a POV hand tosses a small object on a London street, an
- 0-25 s three AI transition demos back to back (supercar 0-8 s, room dissolves to jungle 8-19 s, watch hologram to dinosaurs 19-25 s) before any instruction
- Prompt text types on above each clip: the viewer reads the recipe while watching the result
- 25-45 s method as labelled cards: 'Record your video', 'Screenshot', 'First Frame' / 'Last Frame', then an edit timeline labelled 'iPhone Footage' and 'AI Video'
- about 46-52 s keyword CTA: 'Comment "AI"' caption plus an animated PDF of the prompts; spoken 'type AI in the comments and I'll send you the links'

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | AI-generated video 3 shots (48%), screen recording / screenshot 2 shots (40%), code / template render 2 shots (12%); includes real material in 3 shots (45%) | AI in 3 generations; screen recording / motion graphics in code |
| **Packaging** | 6 subtitle lines (middle, up to 1 rows): white text, black outline, line height 3.6%; entrance: hard in×4, slide in×2; keywords change colour as they are spoken; text label ×328: "SHOT 0o:00-000", "motion release", "step.", "An open h／", "How to make Al", "Left, red gara" …; SFX hits on: text label in ×6, cut ×2 | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（human recording）, 12 distinct effects (17 hits) | voice: record it yourself; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–7.9s | #1 | grab attention | Open on an impossible transition with the prompt typing above it |
| 7.9–25.2s | #2, #3 | show evidence | Second demo: the room disappears → Third demo: hologram to dinosaurs |
| 25.2–31.2s | #4, #5 | add information | Step 1: record yourself → Step 2: screenshot, then make an AI last frame |
| 31.2–52.4s | #6, #7 | call to action | Step 3: generate, stitch, then the keyword CTA → Show the free PDF behind the comment keyword |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 7.9s | grab attention: Open on an impossible transition with the pr… | Typed prompt on black, AI transition of a toy into a red sup… | handheld shake | AI-generated video |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:07.9 · 11.2s | show evidence: Second demo: the room disappears | AI transition: living room dissolves to black and becomes a … | smooth move | AI-generated video |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:19.1 · 6.0s | show evidence: Third demo: hologram to dinosaurs | AI transition: smartwatch hologram, then life-size dinosaurs… | smooth move | AI-generated video |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:25.2 · 2.2s | add information: Step 1: record yourself | 'Record your video' card showing a phone recording of him in… | handheld shake | screen recording / screenshot |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:27.3 · 3.8s | add information: Step 2: screenshot, then make an AI last fr… | Card animation: screenshot frame above an AI-generated last … | static | code / template render |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:31.2 · 18.8s | call to action: Step 3: generate, stitch, then the keyword C… | Tool UI cards, prompt doc, then the edit timeline joining iP… | smooth move | screen recording / screenshot |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:49.9 · 2.5s | call to action: Show the free PDF behind the comment keyword | Animated PDF of the prompts with a page-fold, 'Comment "AI"'… | static (subject moves) | code / template render |

## Cast, scenes and props

- **Visual style**: Dark UI with monospace typed prompt, photoreal AI-on-iPhone transitions, rounded labelled cards on a dark grid.

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #1–#7

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 6 subtitle lines (middle, up to 1 rows): white text, black outline, line height 3.6%; entrance: hard in×4, slide in×2; keywords change colour as they are spoken
- text label ×328: "SHOT 0o:00-000", "motion release", "step.", "An open h|", "How to make Al", "Left, red gara" …
- SFX hits on: text label in ×6, cut ×2

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.20s | text label | SHOT 0o:00-0004 PoV Walk/The.Drop ⏎ Pov  | black text, line height 1.9% (about 25px) | hard out | — |
| 0.00–0.60s | text label | motion release | black text, line height 1.5% (about 19px) | hard out | — |
| 0.00–0.60s | text label | step. | black text, keywords highlighted in white, line height 1.6% (about 20px) | — | — |
| 0.00–0.10s | text label | An open h／ | black text, line height 1.9% (about 25px) | hard out | — |
| 0.00–25.30s | text label | How to make Al transitions | black text, white box, line height 1.8% (about 23px) | hard out | — |
| 0.50–1.10s | text label | Left, red garage doors right. Camera bob | black text, keywords highlighted in white, line height 1.9% (about 25px) | hard in / hard out | pop |
| 0.50–1.10s | text label | An open hand enters frame=.blue jacket s | grey text, keywords highlighted in white, line height 1.8% (about 23px) | type-on / hard out | — |
| 0.50–1.10s | text label | grey | grey text, keywords highlighted in grey, line height 1.4% (about 18px) | hard in / hard out | — |
| 0.50–1.10s | text label | smartwatch Keys float above the palm, th | grey text, keywords highlighted in white, line height 1.9% (about 24px) | hard in | — |
| 0.50–0.60s | text label | tumbling downw | grey text, keywords highlighted in white, line height 2.0% (about 26px) | hard in / hard out | — |
| 1.00–1.10s | text label | motion release | black text, line height 1.6% (about 21px) | hard in / hard out | ding |
| 1.00–1.10s | text label | step. | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 1.00–1.10s | text label | to follow. | black text, grey outline, line height 1.6% (about 20px) | hard in / hard out | — |
| 1.00–1.10s | text label | 00:04-00:08-Impact and Scatter | black text, line height 1.5% (about 19px) | hard in / hard out | — |
| 1.00–1.10s | text label | EFFEcT:Ground-level macro + mecha／ | grey text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 1.50–1.60s | text label | The Drop | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 1.50–1.60s | text label | EFFEct:Handheld Pov + natural camera bob | black text, keywords highlighted in grey, line height 1.8% (about 23px) | hard in / hard out | — |
| 1.50–1.60s | text label | left, red garage doors right. Camera bob | black text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 1.50–2.10s | text label | step. | black text, keywords highlighted in white, line height 1.3% (about 17px) | hard in / hard out | — |
| 1.50–1.60s | text label | An open hand enters frame= blue jacket s | grey text, keywords highlighted in white, line height 1.8% (about 23px) | hard in / hard out | — |
| 1.50–1.60s | text label | smartwatchKeys float above the palm, the | grey text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 1.50–1.60s | text label | 00:04-00:08-.Impact and Scatter ⏎ burst+ | black text, keywords highlighted in grey, line height 1.6% (about 21px) | hard in / hard out | — |
| 1.50–1.90s | text label | AJ | grey text, line height 0.6% (about 8px) | hard in / hard out | — |
| 2.00–2.20s | text label | Pov forward down a quiet.London streetPa | black text, line height 1.6% (about 21px) | hard in | — |
| 2.00–2.20s | text label | left, red garage doors right. Camera bob | grey text, keywords highlighted in white, line height 1.8% (about 23px) | hard in / hard out | — |
| 2.00–2.20s | text label | SmartwatchKeysfloat above the paLm, then | black text, keywords highlighted in white, line height 1.9% (about 25px) | hard in / hard out | — |
| 2.00–2.60s | text label | -.Impact and Scatter ⏎ EFFEcT:Ground-Lev | black text, keywords highlighted in white, line height 1.7% (about 21px) | hard in | — |
| 2.00–2.20s | text label | mechanical components scatter outward.Ea | black text, keywords highlighted in white, line height 1.8% (about 23px) | hard in / hard out | — |
| 2.00–2.10s | text label | Camera drops Low, tracking the assembly. | black text, keywords highlighted in white, line height 1.4% (about 18px) | hard in / hard out | — |
| 2.00–2.10s | text label | 00:08-00:1 | black text, keywords highlighted in blue, line height 1.6% (about 20px) | hard in / hard out | — |
| 2.50–2.60s | text label | An open hand enters frame | black text, keywords highlighted in grey, line height 1.2% (about 16px) | hard in / hard out | — |
| 2.50–2.60s | text label | grey | black text, line height 1.0% (about 13px) | hard in / hard out | — |
| 2.50–2.70s | text label | SmartwatchKeys,float above the palm,.the | black text, keywords highlighted in grey, line height 1.6% (about 20px) | hard in | — |
| 2.50–2.60s | text label | tumbling downward in slow motion as the  | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 2.50–2.60s | text label | to follow. | black text, line height 1.6% (about 21px) | hard in / hard out | — |
| 2.50–2.60s | text label | Keys strike the asphalt and split apart  | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 2.50–2.60s | text label | EFFEcT: Ground-Level tracking +welding l | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 2.50–2.60s | text label | mechanical sound design | grey text, keywords highlighted in grey, line height 1.7% (about 22px) | hard in / hard out | — |
| 2.50–2.60s | text label | A steel s／ | black text, keywords highlighted in grey, line height 1.7% (about 22px) | hard in / hard out | — |
| 3.00–3.10s | text label | -Impact and Scatter | black text, keywords highlighted in blue, line height 1.6% (about 20px) | hard in / hard out | — |
| 3.00–3.10s | text label | 00:04-00:08 | black text, keywords highlighted in grey, line height 1.3% (about 17px) | hard in / hard out | — |
| 3.00–3.10s | text label | burst +.speed ramp | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 3.00–3.20s | text label | mechanical components scatter outward.Ea | grey text, keywords highlighted in white, line height 1.8% (about 23px) | hard in / hard out | — |
| 3.00–3.20s | text label | multiplies.and interlock. Gears,pistons, | grey text, keywords highlighted in white, line height 1.9% (about 25px) | hard in / hard out | — |
| 3.00–3.60s | text label | Suspension wishbones Lock into place. Br | black text, keywords highlighted in white, line height 1.7% (about 22px) | hard out | — |
| 3.00–3.10s | text label | clamp around spinning discs. Alloy whe／ | grey text, keywords highlighted in white, line height 1.5% (about 19px) | hard in / hard out | — |
| 3.50–3.60s | text label | EFFECT: Ground ⏎ burst + speed ramp | black text, keywords highlighted in grey, line height 1.3% (about 17px) | hard in / hard out | — |
| 3.50–3.60s | text label | mechanical particle | black text, line height 1.2% (about 15px) | hard in / hard out | — |
| 3.50–3.60s | text label | eve | black text, keywords highlighted in grey, line height 0.8% (about 10px) | hard in / hard out | — |
| 3.50–3.60s | text label | mac | black text, line height 0.8% (about 10px) | hard in / hard out | — |
| 3.50–3.70s | text label | mechanical components scatter outward. E | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 3.50–3.70s | text label | multiplies and interlock. Gears, pistons | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 3.50–3.70s | text label | EFFEct:Ground-Level tracking+ welding Li | grey text, keywords highlighted in white, line height 1.9% (about 25px) | hard in | — |
| 3.50–3.60s | text label | EFFECT:RI | black text, keywords highlighted in white, line height 1.3% (about 17px) | hard in / hard out | — |
| 4.00–4.10s | text label | Gears, | black text, keywords highlighted in grey, line height 1.2% (about 16px) | hard in / hard out | — |
| 4.00–4.10s | text label | multiplies | black text, keywords highlighted in grey, line height 1.2% (about 15px) | hard in / hard out | — |
| 4.00–4.10s | text label | interlock | black text, line height 0.9% (about 12px) | hard in / hard out | — |
| 4.00–4.10s | text label | pistons, | black text, line height 1.1% (about 14px) | hard in / hard out | — |
| 4.00–4.10s | text label | rods | black text, bold, line height 1.0% (about 13px) | hard in / hard out | — |
| 4.00–4.10s | text label | and | black text, line height 0.8% (about 10px) | hard in / hard out | — |
| 4.00–4.10s | text label | Camera drops low, tracking the assembly. | grey text, keywords highlighted in grey, line height 1.6% (about 20px) | hard in / hard out | — |
| 4.00–4.10s | text label | 00:08-00:18-Chassis Assembly | black text, line height 1.5% (about 19px) | hard in / hard out | — |
| 4.00–4.10s | text label | EFFEct:Ground-Level tracking+welding lig | grey text, keywords highlighted in white, line height 2.1% (about 27px) | hard in / hard out | — |
| 4.00–4.10s | text label | mechanical sound design | grey text, keywords highlighted in white, line height 1.6% (about 20px) | hard in / hard out | — |
| 4.00–4.20s | text label | Suspension wishbones lock into place.Bra | black text, line height 1.8% (about 23px) | hard in / hard out | — |
| 4.00–4.10s | text label | by spoke tyres inflating in a single pul | grey text, keywords highlighted in white, line height 1.6% (about 20px) | hard in / hard out | — |
| 4.00–4.10s | text label | 00:18-00:28-BodyworkRise ⏎ carbon rivet  | black text, keywords highlighted in grey, line height 1.6% (about 20px) | hard in / hard out | — |
| 4.00–4.10s | text label | EFFEcT: Rising crane+hydraulic panelanim | black text, keywords highlighted in white, line height 1.8% (about 23px) | hard in / hard out | — |
| 4.50–4.60s | text label | -.Chassis Assembly | grey text, line height 1.6% (about 21px) | hard in / hard out | — |
| 4.50–4.60s | text label | 00:08-00:18 ⏎ + mechanical sound design | black text, keywords highlighted in grey, line height 1.4% (about 18px) | hard in / hard out | — |
| 4.50–4.60s | text label | EFFEct:Ground-level tracking +welding li | grey text, keywords highlighted in grey, line height 2.1% (about 27px) | hard in / hard out | — |
| 4.50–4.60s | text label | EFFEcT: Rising crane+hydraulic panel ani | grey text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 4.50–4.60s | text label | carbon rivet sequence | grey text, keywords highlighted in white, line height 1.6% (about 21px) | hard in / hard out | — |
| 4.90–5.20s | text label | Irom the centre_outward. ⏎ Suspension wi | black text, line height 1.4% (about 18px) | hard out | — |
| 4.90–5.10s | text label | clamp_around spinning discsAlLoy wheels  | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 5.00–5.10s | text label | A steel sublrame we lds. | black text, line height 1.2% (about 16px) | hard in / hard out | — |
| 5.00–5.10s | text label | EFFEcT: Rising crane +hydraulic panel an | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 5.00–5.60s | text label | carbon rivet sequence | grey text, keywords highlighted in white, line height 1.4% (about 18px) | hard in | — |
| 5.00–5.60s | text label | with a_hydraulic hiss Glass slides into  | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in | — |
| 5.00–5.60s | text label | 00:28-00:36..Rear Completion | black text, line height 1.6% (about 21px) | hard in | — |
| 5.00–5.10s | text label | carbon fin assemb／ | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 5.50–5.60s | text label | tyres inflating ⏎ 00:18-00:28-BodyworkRi | black text, keywords highlighted in grey, line height 1.3% (about 17px) | hard in / hard out | — |
| 5.50–5.60s | text label | in a single pulse | black text, keywords highlighted in grey, line height 1.2% (about 16px) | hard in / hard out | — |
| 5.50–5.60s | text label | by spoke, | black text, bold, line height 1.0% (about 13px) | hard in / hard out | — |
| 5.50–5.60s | text label | EFFEcT: Rising crane+ hydraulic panel an | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 5.50–5.60s | text label | Carbon floor panels rivet front to rear. | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 5.50–5.60s | text label | wing lock | black text, keywords highlighted in grey, line height 1.6% (about 20px) | hard in / hard out | — |
| 5.90–6.20s | text label | EFFEcT: Rising crane ⏎ carbon rivet sequ | black text, keywords highlighted in grey, line height 1.5% (about 19px) | hard in / hard out | — |
| 5.90–6.10s | text label | with a hydraulic hiss Glass slides into  | grey text, keywords highlighted in white, line height 1.6% (about 20px) | hard in / hard out | — |
| 5.90–6.10s | text label | Splitter extends and locks. Headlights r | grey text, keywords highlighted in white, line height 1.6% (about 20px) | hard out | — |
| 5.90–6.10s | text label | EFFEcT: Handheld tracking arc + carbon f | grey text, keywords highlighted in white, line height 1.7% (about 22px) | hard in / hard out | — |
| 6.00–6.10s | text label | nimaton | black text, line height 1.2% (about 15px) | hard in / hard out | — |
| 6.00–6.10s | text label | panel | black text, bold, line height 1.0% (about 13px) | hard in / hard out | — |
| 6.00–6.10s | text label | hyuraulic | black text, line height 0.9% (about 12px) | hard in / hard out | — |
| 6.00–6.10s | text label | fold over and press flush | black text, line height 1.5% (about 19px) | hard in / hard out | — |
| 6.00–6.10s | text label | Rear Completion | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 6.00–6.10s | text label | up blade swings horizontal and locks wit | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 6.00–6.60s | text label | clunk. | black text, keywords highlighted in white, line height 1.3% (about 17px) | hard in | — |
| 6.00–6.10s | text label | 00:36-00:40 -.The Reveal Hold ⏎ EFFECT:  | black text, keywords highlighted in grey, line height 1.4% (about 18px) | hard in / hard out | — |
| 6.50–6.60s | text label | Splitter extends and locks. Headlights r | grey text, keywords highlighted in grey, line height 1.9% (about 24px) | hard in / hard out | — |
| 6.50–6.60s | text label | wing lock | grey text, keywords highlighted in white, line height 1.6% (about 20px) | hard in / hard out | — |
| 6.50–6.60s | text label | Camera drifts to the rear quarter:Diffus | black text, keywords highlighted in white, line height 1.8% (about 24px) | hard in / hard out | — |
| 6.50–6.60s | text label | together Like shuffled cards.Wing uprigh | black text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 6.50–6.60s | text label | up, | black text, line height 1.3% (about 17px) | hard in / hard out | — |
| 6.50–6.60s | text label | shimmer ⏎ breathing. The comolel | grey text, keywords highlighted in white, line height 1.2% (about 16px) | hard in / hard out | — |
| 6.50–6.60s | text label | Camera settles into a three-quarter fron | black text, keywords highlighted in white, line height 1.6% (about 20px) | hard in / hard out | — |
| 6.50–7.60s | text label | wing lock | black text, line height 1.5% (about 19px) | hard in / shrink out | — |
| 7.00–7.60s | text label | 00:28-00:36-Rear Completion | black text, line height 1.6% (about 20px) | hard in / hard out | — |
| 7.00–7.10s | text label | together Like shuffled cards.Wing uprigh | grey text, keywords highlighted in white, line height 1.9% (about 25px) | hard in / hard out | — |
| 7.00–7.10s | text label | up blade swings horizontal and Locks wit | black text, line height 1.7% (about 22px) | hard in / hard out | — |
| 7.00–7.80s | text label | clunk. | grey text, keywords highlighted in white, line height 1.3% (about 17px) | hard in / hard out | — |
| 7.00–7.80s | text label | 00:36-00:40-TheReveal Hold | black text, line height 1.5% (about 19px) | hard in / hard out | — |
| 7.00–7.80s | text label | shimmer | grey text, keywords highlighted in white, line height 1.2% (about 16px) | hard out | — |
| 7.00–7.10s | text label | breathing The completed red hypercar sit | grey text, keywords highlighted in white, line height 1.9% (about 24px) | hard in / hard out | — |
| 7.00–7.10s | text label | quiet London street. Badge catches the o | black text, line height 1.5% (about 19px) | hard in / hard out | — |
| 7.30–7.80s | text label | light.Heat shimmer behind | grey text, keywords highlighted in white, line height 1.6% (about 21px) | hard in / hard out | ding |
| 7.30–7.80s | text label | the rear.The camera | grey text, keywords highlighted in white, line height 1.3% (about 17px) | hard in / hard out | — |
| 7.30–7.80s | text label | holds.No cut. | black text, line height 1.6% (about 21px) | hard in / hard out | — |
| 7.50–7.60s | text label | Camera drifts to the rear quarter.Diffus | black text, line height 1.6% (about 21px) | hard in / hard out | — |
| 7.90–8.20s | text label | -TheSetup/Pre-Snap | black text, keywords highlighted in grey, line height 1.7% (about 22px) | hard in / hard out | — |

</details>

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Sound effects** (17 hits, 12 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 3 | 0.4s, 41.0s, 43.0s | text label "Left, red garage" appears |
| F2 | [listen](sfx/sfx_02.wav) | ding | 2 | 1.2s, 27.4s | text label "motion release" appears; cut |
| F3 | [listen](sfx/sfx_03.wav) | ding | 1 | 7.3s | text label "light.Heat shimm" appears |
| F4 | [listen](sfx/sfx_04.wav) | ding | 2 | 12.5s, 21.6s | text label "VR" appears; text label "EFFEcT:.Tight ma" appears |
| F5 | [listen](sfx/sfx_05.wav) | click | 1 | 17.8s | text label "Solid. Untouched" appears |
| F6 | [listen](sfx/sfx_06.wav) | click | 1 | 29.7s | — |
| F7 | [listen](sfx/sfx_07.wav) | ding | 1 | 32.3s | — |
| F8 | [listen](sfx/sfx_08.wav) | pop | 1 | 34.6s | — |
| F9 | [listen](sfx/sfx_09.wav) | ding | 1 | 39.6s | — |
| F10 | [listen](sfx/sfx_10.wav) | pop | 1 | 44.8s | — |
| F11 | [listen](sfx/sfx_11.wav) | pop | 1 | 49.8s | cut |
| F12 | [listen](sfx/sfx_12.wav) | pop | 2 | 50.5s, 51.6s | — |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -16.8 dBFS, peak -1.6 dBFS
- sound runs across cuts, laid in post as one bed (background changes 7.1dB at cuts vs 4.7dB within shots)
- Voice on 69% of the duration, pitch about 180.0Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: He talks to camera in the arched webcam card from 0 s ('I've just spent the last 48 hours...'); mouth shapes change in sync (10 fps crop 0-2 s), big open-mouth expression on the first word.
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- Shot #4 (25.2–27.3s): photo / image: real material or generated, to confirm
- Shot #5 (27.3–31.2s): embedded video clip, photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a AI story short. Do the steps in this order; the detail for each is in the matching subsection below. 40% of the time is a screen tutorial / software demo; its steps are included.

1. **Write the content**: write yours in the same 4 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot, screen recording) needs the original files, listed under “What to prepare”
3. **Generate**: 3 calls (25 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
6. **Voice**: the original is human recording; record it yourself or use TTS; delivery per “Acting and emotion”
7. **Edit**: follow the order and lengths in the shot list; the original has 7 shots at 7.5s each; 6 transitions under “Edit”
8. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
9. **Sound effects**: 17; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #4, #6, 20.9s in all
  - **screen recording** (part of the frame x4% y11% w94% h64%): shots #7, 2.5s in all

### AI generation

**3 generations, 25 s in total**

> ⚠️ G1, G2, G3: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–7.9s | 7.9s | reference images |
| G2 | #2 | 7.9–19.1s | generate 12s, trim to 11.2s | reference images |
| G3 | #3 | 19.1–25.2s | generate 7s, trim to 6.0s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (3)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_003_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot003.png` |

- **#1 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Typed prompt on black, AI transition of a toy into a red supercar on a London street, title pill, presenter in an arched webcam card
- **#2 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. AI transition: living room dissolves to black and becomes a jungle; prompt text updates above
- **#3 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. AI transition: smartwatch hologram, then life-size dinosaurs around him

</details>

<details><summary>G1 · shots #1 · 7.9s</summary>

- reference images: source frames of shots #1 (subtitles erased)
- Acting #1 (key): excited (strong) · mouth wide open, eyebrows up on the first word (voice first, then drive, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Typed prompt on black, AI transition of a toy into a red supercar on a London street, title pill, presenter in an arched webcam card.Acting (openly expressed, features stay natural): mouth wide open and eyebrows raised on the first word, then leans in and points (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #2 · 11.2s</summary>

- reference images: source frames of shots #2 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] AI transition: living room dissolves to black and becomes a jungle; prompt text updates above. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #3 · 6.0s</summary>

- reference images: source frames of shots #3 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] AI transition: smartwatch hologram, then life-size dinosaurs around him. (composition: <Picture 1>)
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

- Part 1: shots #4–#7 (25.2–52.4s); #4, #6 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #4 | 25.2–27.3s | vector shapes | 'Record your video' card showing a phone recording of him in the living room. | static frame, elements move inside it | white, orange | — |
| #5 | 27.3–31.2s | vector shapes | Card animation: screenshot frame above an AI-generated last frame with a motorbike. | static | white, orange | Screenshot |
| #6 | 31.2–49.9s | data chart | Tool UI cards, prompt doc, then the edit timeline joining iPhone footage and the AI clip; 'Comment "AI"' caption appears. | static frame, elements move inside it | white, orange | — |
| #7 | 49.9–52.4s | UI / document | Animated PDF of the prompts with a page-fold, 'Comment "AI"' caption, webcam card below. | static frame, elements move inside it | ground #1c1c1c · #030303 #f5f6f8 #c3c2c0 #9f9385 · drawn #f7f7f8 #c0b3a3 #7b6a61 | Comment"AI" |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #5 | 27.3–31.2s | #171717 | #a09992, centre (0.51, 0.54), radius 0.38 | #b4a697 #7f746a #dddbd3 | 184 | 0.12 0.27 0.85 0.99 | pans (-0.1%, -1.8%)/s |
| scene_02 | #7 | 49.9–52.4s | #181817 | #f7f7f7, centre (0.35, 0.46), radius 0.41 | #fbfbfb #c4b59b #867264 | 285 | 0.05 0.22 0.78 0.99 | near still |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #4 25.2–27.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #5 27.3–31.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #6 31.2–49.9s (dissolve in) · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #7 49.9–52.4s (wipe in) · 3 events</summary>

![#7 49.9–52.4s (wipe in)](shots/shot_007_strip.jpg)

- Ground #1c1c1c; other main colours #030303 #f5f6f8 #c3c2c0 #9f9385; drawn layer #f7f7f8 #c0b3a3 #7b6a61
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#7 49.9–52.4s (wipe in)](shots/shot_007_elements.jpg)

- S1. never moves: shape / text block · x 27%–31%, y 32%–35% · #f6f4f7 · [crop](shots/shot_007_st_01.jpg)
- S2. never moves: shape / text block · x 44%–60%, y 32%–34% · #f6f4f7 · text “Dreamina Soedance2.0 Video Prompt / Dreamina Seedanco20VideoPrompt” · [crop](shots/shot_007_st_02.jpg)
- S3. never moves: shape / text block · x 67%–76%, y 32%–36% · #f7f5f9 · [crop](shots/shot_007_st_03.jpg)
- S4. never moves: shape / text block · x 69%–76%, y 57%–59% · #f6f4f7 · [crop](shots/shot_007_st_04.jpg)
- S5. never moves: shape / text block · x 27%–75%, y 71%–75% · #f4f2f5 · text “Comment"AI"” · [crop](shots/shot_007_st_05.jpg)
- S6. never moves: shape / text block · x 4%–33%, y 82%–100% · #bbc3bb · [crop](shots/shot_007_st_06.jpg)
- [crop L1](shots/shot_007_ly_01.jpg) [crop L2](shots/shot_007_ly_02.jpg) · Continuous layer: 33% of the frame moves through the whole shot (x 4%–80%, y 20%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 50.98–51.05s · middle (x 51%–76%, y 61%–62%) · disappears, instant · #b3b0b2 · [crop](shots/shot_007_el_01.jpg)
2. 51.65–52.12s · top (x 27%–80%, y 20%–30%) · changes, moves leftward, ease-in-out · #8c867a · [crop](shots/shot_007_el_02.jpg)
3. 52.12–52.18s · middle left (x 24%–29%, y 31%–56%) · appears, instant · #b2b0b3 · [crop](shots/shot_007_el_03.jpg)

</details>

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Rourke Heath | excited (strong) ★key | mouth wide open, eyebrows up on the first word | leans in, points | fast, energetic | voice first, then drive |

- **voice first, then drive**: Speaking: make the voice with its delivery first (TTS with tone tags only where the emotion turns, or a real recording), then drive mouth and face from that audio (Kling Avatar, OmniHuman); with a video model that makes sound itself, put the line and its delivery in the prompt together

### Edit

- Cut in the order and lengths of the shot list
- Approach: Stacked layers: typed prompt, result clip, title pill, webcam; card-style UI steps on a dark grid
- Rhythm: 7.5s per shot; transitions dissolve×1, jump cut×4, wipe×1

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 30.7–31.6s | #6 | dissolve, 1.0s |
| 49.7–50.0s | #7 | wipe, leftwards, 0.3s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:07.875 · AI-generated video + code / editor overlays (text labels, subtitles, title)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Typed prompt on black, AI transition of a toy into a red supercar on a London street, title pill, presenter in an arched webcam card.
- Acting: excited (strong) · mouth wide open, eyebrows up on the first word; delivery: fast, energetic
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): SHOT 0o:00-0004 PoV Walk/The.Drop, EFFEcT Handheld Pov + naturalcamera bob + slow, motion release
- Text track (text/bottom): How to make Al transitions
- Text track (subtitle/middle): SHOT 0o:00-0004 PoV Walk/The.Drop / EFFEcT Handheld Pov + naturalcamera bob  / motion release / Pov forward down a quiet.London street.P
- Text track (subtitle/middle): An open h| / EFFEcT:Ground-level macro + mecha| / mechanical components scatter outw| / AJ
- Text track (title/top): SHOT 0000-00:04- POV WaLk/The Drop / SHOT_0O:00-0004-POV Walk / The Drop / EFFEct:Handheld Pov + natural camera bob
- [AI assistant review] POV iPhone street footage where a tossed object assembles into a red supercar: parts fly in with no physical rig
- [AI assistant review] Monospace shot-script types on above the clip
- [AI assistant review] Arched webcam card and 'How to make AI transitions' pill below

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI first/last-frame transitions on iPhone footage
  - Duplicate frames follow a 24→30 pattern (12%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#2 00:07.875–00:19.125 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: AI transition: living room dissolves to black and becomes a jungle; prompt text updates above.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): SHOT00:00-00:02, -TheSetup/Pre-Snap, EFFECT:Slightly, SHOT 00:00-00:02-TheSetup /Pre-Snap, SHOT 00:00-0002-TheSetup/Pre-Snap, EFFEcT:Slightly low-angle frame + mixed natural and
- Text track (text/bottom): How to make Al transitions
- Text track (subtitle/middle): SHOT00:00-00:02 / -TheSetup/Pre-Snap / EFFECT:Slightly / Low-angle frame + mixed natural and
- Text track (subtitle/middle): SHOT 00:00-00:02-TheSetup/Pre-Snap / EFFEct: Slightlylow-angle frame  mixed n / interior warmth / Man stands in a Living room. Blue oversh
- Text track (subtitle/middle): AJ / Al / 0007-0010- / EFFEcT: Upward tracking into|
- [AI assistant review] Living room with a headset; floor and room dissolve to black, then a jungle grows around him

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI first/last-frame transitions on iPhone footage
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Duplicate frames follow a 24→30 pattern (12%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#3 00:19.125–00:25.167 · AI-generated video + code / editor overlays (text labels, subtitles, title)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: AI transition: smartwatch hologram, then life-size dinosaurs around him.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): 00:00-00:01, -Watch Activation, EFFEcT:.Tight macro+cyan pulse + holographic
- Text track (text/bottom): How to make Al transitions
- Text track (subtitle/middle): 00:00-00:01 / -Watch Activation / EFFEcT:.Tight macro+cyan pulse + hologra / projection
- Text track (subtitle/middle): (00:01-00:02) / HUD Population / EFFEcT: Digital wipe + panel load / Faur nrehi
- Text track (subtitle/middle): Record your video. / 00:00:00
- [AI assistant review] Watch projects a cyan hologram, dinosaurs appear in a car park

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Reviewed by eye: AI first/last-frame transitions on iPhone footage
  - Duplicate frames follow a 24→30 pattern (13%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#4 00:25.167–00:27.333 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: 'Record your video' card showing a phone recording of him in the living room.
- Text track (text in the picture/middle): Record your video / 00:00:00 / 00:00:01 / Screenshot
- Text track (text in the picture/middle): 0.5 / EE
- [AI assistant review] Phone camera recording UI with red record button and 'Record your video' label

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: tool and editor UI
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.05, 135 colours, 38% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#5 00:27.333–00:31.167 · code / template render</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Card animation: screenshot frame above an AI-generated last frame with a motorbike.
- Text track (text in the picture/middle): Screenshot / Soreenshot
- Text track (text in the picture/middle): Screenshot
- Text track (text in the picture/middle): Al / AI
- [AI assistant review] Labelled cards 'Screenshot' and 'AI' (motorbike in the same room), then 'First Frame' / 'Last Frame'

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip, photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: motion-graphic cards and PDF animation
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 131 colours, 34% flat blocks
  - Duplicate frames follow a 24→30 pattern (13%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#6 00:31.167–00:49.917 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Tool UI cards, prompt doc, then the edit timeline joining iPhone footage and the AI clip; 'Comment "AI"' caption appears.
- Text track (text in the picture/bottom): P20 / CAW / Sdao20. / O
- Text track (text in the picture/middle): FirstFrame / First Frame / Ent / rootsm
- Text track (text in the picture/middle): Last Frame / Al Video / Dre / AI Video v
- Text track (text in the picture/middle): First frame / Last frame / rofo / s the keysdo
- [AI assistant review] First/last frame upload UI with 'AI Video' dropdown
- [AI assistant review] Prompt document
- [AI assistant review] Edit timeline with 'iPhone Footage' and 'AI Video' clips; 'Comment "AI"' caption from about 46 s

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: tool and editor UI
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.13, 205 colours, 31% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#7 00:49.917–00:52.417 · code / template render; brings in real material (screen recording)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Animated PDF of the prompts with a page-fold, 'Comment "AI"' caption, webcam card below.
- Text track (text in the picture/bottom): Comment"AI"
- Text track (text in the picture/middle): Originallmago / Allmoge / Dreamina Soedance2.0 Video Prompt / nc n
- Text track (text in the picture/middle): bcts w eoch s / pom.tenr / tng / ardinsowmo
- Text track (text in the picture/middle): trocang the asencty /  cps c ud sg dcy ts buld  byost / noting in a singe pue / r-hant pis puh trogton bneah.Comer trock
- [AI assistant review] White PDF pages fold open in a 3D page-turn on dark background with 'Comment "AI"' below

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: mixed (includes real material): screen recording
  - screen recording: a light UI panel holding 26 text items (25 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: motion-graphic cards and PDF animation
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Duplicate frames follow a 24→30 pattern (15%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: screen recording (part of the frame x4% y11% w94% h64%)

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

# Notion, "Introducing Notion 3.0: Agents"

Study only. Local copy lives in `../media/notion-3-agents.mp4` (git-ignored). Do not republish. We copy techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=R1cF4T4lgI4
- Channel: Notion (351,000 subscribers at pull time)
- Uploaded: 2025-09-18. Duration: 90 s. 1920x1080, 24 fps, VP9. Audio Opus.
- Views 15,760,453. Likes 6,363 (0.04%). Comments 189.
- Caveat from the pick list: like rate is tiny against the view count, so reach is probably paid. Use this for craft and structure only.
- Captions: none retrievable (YouTube returned HTTP 429 on every caption fetch, four tries over several minutes; `--no-whisper`). Frames only. All words below are on-screen text read from frames. I did not confirm any spoken voice-over. The audio level is steady music-like with no speech-shaped gaps, so treat it as text-and-music led.
- Method: ffmpeg scene detection at 0.3, 0.15 and 0.08; contact sheet at 1 frame per 3 s; key frames at 0, 1, 2, 3 s and each turn; per-second RMS, silencedetect, ebur128 (integrated -15.2 LUFS, loudness range 9.5 LU, peak -0.7 dB).
- Key frames (8, each under 20 KB): `frames/notion-3-agents/`

## Hook, first 3 s
- 0.0 - 1.2 s: Notion cube logo on a warm off-white field with a mouse cursor drifting across it. Audio near silent.
- 1.2 s: logo cuts to a hand-drawn line avatar (man with round glasses) and the words "You assign the tasks." Centred, under the avatar.
- 2.0 s: the line stays. A second line is added under it, "Your Agents do the work.", and the single avatar becomes a row of small round character faces (hard hat, headset, red eyes) around him. No cut on the text, only the avatar row grows.
- Read: a two-beat claim (you do X / they do Y) that states the whole product in 8 words. No face or voice. It still works as a hook because the line is a complete promise and builds in two steps inside 3 s. First 1.2 s is brand sting and is dead air for a cold viewer; do not copy that part.

## Structure, beat by beat (times +/- 0.5 s; cuts from detection)
| t (s) | Beat |
|---|---|
| 0.0 - 1.2 | Logo + cursor on cream. |
| 1.2 - 2.0 | Avatar + "You assign the tasks." |
| 2.0 - 4.0 | + "Your Agents do the work." and the crew of faces. Hard cut at 4.04. |
| 4.0 - 10.0 | Product UI ("Andy's OS" page) as a small browser window floating on a solid blue field. Cursor travels to the agent button bottom right. Cut at 10.04. |
| 10.0 - 21.2 | Back to cream, big UI. Agent setup: a carousel of personality icons (mustache, duck, pencil, chili, cowboy hat) with the picked one boxed in blue; a name field ("Lucky") and a role dropdown ("Bug Wrangler"). |
| 21.2 - 22.9 | Cowboy-hat face grows big with a speech bubble: "Howdy, Partner!" |
| 22.9 - 25.2 | Macro zoom on the prompt as it types ("Cr|", "...g tracking|"). 14 cuts in 2.2 s, one about every 0.125 s (3 frames), each cut lands on a keystroke. |
| 25.2 - 32.0 | Pull back to the chat panel on blue. The full prompt finishes typing, cursor moves to the blue send button. |
| 32.0 - 34.5 | Cream card: cowboy face + "Thinking" + three coloured dots (yellow, red, blue). |
| 34.5 - 45.2 | Blue-framed screen: "Bug Tracking Dashboard" page builds on the left while the agent panel on the right shows its search (chips: Notion, Slack, Notion Mail) and a result list. |
| 45.2 - 48.5 | Cream card: "What can I wrangle up for ya?" with a second typed prompt ("...and assign|"). |
| 48.5 - 49.8 | Wide shot of the page with the table filling in. Cut at 49.83. |
| 49.8 - 57.3 | Hero close-up of the "Bug Tracker" table. Status pills (In progress, Blocked, In Review, New) and priority tags (P0, P1, P2) fill in. Prompt card again at about 52 to 55 s ("...AND write a summary"). |
| 57.3 - 60.2 | Wide blue-framed table with assignees filled. |
| 60.2 - 61.5 | Close-up of a bug page, plus a "Transcribe" button popup in a floating card. |
| 61.5 - 66.0 | Cream: a meeting-notes block with a live waveform and a headset-wearing agent face. Transcript text appears line by line. Bars-only frame at 62 s. |
| 66.0 - 70.8 | Empty prompt, then a third prompt types: "Update bug tracker based on @Bug Catchers Meeting Today". |
| 70.8 - 75 | Table flips every status to green "Complete". |
| 75 - 77 | Payoff card: cowboy face + "Yeehaw, all complete! What should we build next?" |
| 77 - 83.1 | Agent cards ("Bug Wrangler", "Code Reviewer", "Market Research Agent"...). The camera pulls out until it is a wall of about 40 small agent tiles. |
| 83.1 - 85.1 | Centre card: glasses avatar + "Your team of Agents are ready to work". |
| 85.1 - 86.5 | "Get started at notion.com" |
| 86.5 - 90.0 | Notion logo. Music fades 86 to 89 s. |

## Shot count and rhythm
- At 0.3 (the standard test): 6 hard cuts, so 7 shots, average 12.9 s. Cuts at 4.04, 25.17, 49.83, 57.33, 60.17, 61.50 s. Shot lengths: 4.0, 21.1, 24.7, 7.5, 2.8, 1.3, 28.5 s. The film is low on hard cuts because most change is camera zoom, dissolves and UI motion inside a shot.
- At 0.15: 24 events. 14 of them sit in 22.9 to 25.2 s (the keystroke burst). Collapsing that burst gives about 14 beats, average about 6.4 s.
- At 0.08: 37 events, the rest are soft changes (zoom steps, UI state changes), not cuts.
- Pattern: slow, slow, then a deliberate acceleration (7.5 s, 2.8 s, 1.3 s between 49.8 and 61.5 s) into the transcribe moment, then a long steady hold on the payoff and the zoom-out wall. One short extreme burst (keystroke cuts) near the first act.
- Transitions: hard cuts between the cream card and the blue-frame screen recording; the same UI is shown at two scales (small in the blue frame, big full-bleed on cream) and the film alternates between them every 5 to 15 s.

## Caption style
- Words are the narrative. Sans-serif, geometric/grotesque, semibold to bold, sentence case, black on a warm off-white (colours judged by eye from frames, not sampled).
- Position: centred, directly under the avatar or illustration, about 7 to 9% of frame height tall.
- Delivery: a full line appears at once (no word-by-word), a second line is added under it later. The only typewriter text is in the product UI prompts, with a caret.
- Emphasis: none by colour or size. Emphasis comes from the avatar and timing. Capital "Agents" is the only stressed word.
- Character voice lines ("Howdy, Partner!", "Yeehaw, all complete!") are set in a speech bubble or as a short card, in the same font.

## Motion graphics
- Hand-drawn line mascot with swappable accessories (hat, headset, pencil, duck, chili) used as a reaction device: "Thinking" with three coloured dots, speech bubble greeting, "Yeehaw" completion.
- Real UI shown as a screen recording with a visible mouse cursor and a blue send button; cursor movement and clicks drive the beats.
- Floating browser window on a flat blue field, with soft shadow and rounded corners.
- Zoom and pull-back moves on the screen recording, including a macro zoom into text while it types.
- Carousel highlight (box slides to the selected item) and a zoom-out reveal to a tile wall.
- Waveform bars and live transcript for the audio moment.

## Sound, music, silence
- Measured, not listened to. 0 to 9 s sits near -30 dB RMS (quiet bed or ambience). At 10 s the level jumps about 12 dB to -17 dB, matching the cut at 10.04 s. From 21 s a 2 to 4 dB pulse repeats about every 4 s (a bar accent, probably a hit or beat). Steady to 86 s, then a fade to silence by 89 s.
- Integrated loudness -15.2 LUFS, peak -0.7 dB. Only silence over 0.4 s is the final 0.7 s.
- No speech-shaped gaps, so assume no voice-over.

## Framing and camera
- No live camera. All footage is screen recording plus drawn graphics.
- Two layouts only: (1) cream card, centred, large and simple; (2) blue field with the app window inset. Both keep the subject in the middle third.
- Cursor is always visible and slow, so the eye follows it.
- Scale changes are the camera: pull-back at 25 s, macro at 23 s, wall zoom-out at 77 to 83 s.

## Ending / CTA
- Zoom-out wall of all agent tiles, then "Your team of Agents are ready to work", then "Get started at notion.com", then the logo. Three cards in about 7 s, each on cream, black text, no button, no urgency language. The URL is the only CTA.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. Two-step hook text. Put the claim up as line one at 1 s, add the payoff as line two at 2 s without a cut. For our countdown: line one "Day 12. First paid user." (1 s), line two "I have not told my mother." (2 s), over the real phone shot. Gives two reads inside 3 s.
2. Keystroke-synced macro zoom. Cut about every 3 frames in time with typing or a thumb tapping for 2 s, then pull back wide. Use it on the phone footage when the founder types the launch post or the deploy command; the speed feeds the nerves.
3. Two scales of the same screen. Show the phone screen small in our brand-colour frame, then a full-bleed close-up of the one number that matters (signups, MRR, days left). Alternate every 5 to 15 s so a phone screen recording never goes flat.
4. Reaction card for comedy of nerves. A short held card with a face or simple mascot, a one-line deadpan caption and a coloured dot loader ("Thinking" with dots). Use for the wait after hitting deploy; pay it off 2 s later with a "Yeehaw, all complete!" style line ("It shipped. I am fine.").
5. Accelerate to the climax, then hold. Keep the first two-thirds slow, drop shot length from about 7 s to under 2 s in the last 5 s before the result, then hold the payoff for several seconds. Fits the countdown: cuts tighten as the day's deadline nears.
6. Sound arc: near silence for the first 9 s (room tone, taps), music enters with the first reveal and rides about -17 dB to -15 LUFS overall with a pulse every 4 s; fade out at the end card. Cut on the pulse.
7. Series end card: zoom out to a wall of tiles (every earlier day's number card, Day 1 to Day N), then the single line "Day N+1 tomorrow" and the handle. Reuses the same tile asset every day.

## Notes for the editor and motion bots
- Replicable cheaply with HTML/CSS in HyperFrames: flat cream and one accent colour, one sans font, centred captions, caret typing, cursor sprite, tile-wall zoom-out. No generated media needed.
- Their pacing leaves long holds on legible UI. For vertical phone footage, shorten each hold to 2 to 4 s; the film is 16:9 and shown at laptop-demo speed.

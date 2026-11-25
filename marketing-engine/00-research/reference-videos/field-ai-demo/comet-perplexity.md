# Perplexity, "Introducing Comet: Browse at the Speed of Thought"

Study only. Local copy lives in `../media/comet-perplexity-YeldJ4UezDQ.mp4` (git-ignored). Do not republish. We copy techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=YeldJ4UezDQ
- Channel: Perplexity (77,700 subscribers at pull time)
- Uploaded: 2025-07-09. Duration: 72 s (72.3 s). 1920x1080, 25 fps. Audio opus stereo 48 kHz.
- Views 239,670. Likes 4,343 (1.8%). Comments 244.
- Captions: none retrievable (YouTube returned HTTP 429 on caption fetch, and the watch script reports no transcript; `--no-whisper`). Frames only. No spoken words confirmed. I could not verify whether a voice-over exists; the on-screen serif text reads as the script, so treat the piece as text-and-music led.
- Method: ffmpeg scene detection at 0.3, 0.2, 0.15 and 0.1; contact sheet at 1 frame per 2 s; key frames at 0-3 s and each turn; ffmpeg volumedetect, silencedetect and per-2-s RMS.
- Key frames (8, each under 50 KB): `frames/comet-perplexity/`

## Hook, first 3 s
- Words: none.
- Visual: the black Perplexity logo mark, centred and small on a warm off-white (cream) field. It morphs and rotates (0 to 1 s, 2 to 3 s) with a slight RGB-fringe glitch edge. Audio fades in from near silence (about -32 dB at 0 to 2 s) to a peak at about 2 s.
- Read: this is a brand sting, not a hook for a cold viewer. There is no problem, face or promise before 3 s. It works for them because the audience already knows the brand. We should not copy this opening. We should copy what follows it (see below).
- First words appear at about 4 s: "for you." then "Connecting the dots between" (so the line is a promise, built across cards).

## Structure, beat by beat (times from 2 s sampling plus detected cuts, so +/- 1 s)
| t (s) | Beat |
|---|---|
| 0.0 - 3.2 | Logo sting on cream, glitch morph. Cut at 3.24. |
| 3.2 - 8.2 | Serif text cards over drifting dust dots: "for you." / "Connecting the dots between". Blur-in words. Cut at 8.2. |
| 8.2 - 8.6 | Flash transition (cuts at 8.2, 8.56 to 8.64). A small teal globe appears with "Tabs". |
| 8.6 - 15 | Globe grows and changes colour (teal, red, dark). A vertical "rolodex" of words scrolls past with strong depth-of-field blur: Tabs / Emails / Calendars / Socials / Life. |
| 14 - 16 | Card: "Ask more". Cut at 16.08. |
| 16.1 - 25 | Product demo 1, Google Maps in London. The browser window is shown full-frame, then a prompt types in: "Start from the Tower of London on this map. Create a walking route to visit the top 5 major tourist locations." The assistant panel streams the answer. Cursor is visible. Cuts at 20.6 and 21.44 (zoom out to the full window with soft shadow). |
| 26 - 27 | Card: "Understand more" (orange corner flash at the transition). |
| 28 - 37 | Product demo 2, Reddit "Keanu Reeves AMA" page. Cut 29.32 into the page, 30.48 to the assistant open. Lower-third label appears: `TOGGLE ASSISTANT HOTKEY: ⌥ A`. Prompt typed ("Summarize all the answers"), answer streams, panel scrolls. |
| 38 - 39 | Card: "and do more than ever" with a red sphere. |
| 40 - 49 | Product demo 3, voice mode. The browser window rises into frame from the bottom edge. Cursor clicks the voice control. A dotted particle ring (voice orb) pulses. At about 46 to 50 s a pill appears at top: source icons + "10 sources". Loudest moment at about 40 s (about -10 dB RMS, a click or whoosh hit). |
| 50.4 - 62 | Cut to demo 4: a YouTube keynote (stage presenter) inside the browser window; partial big glyphs and an arrow appear beside the video (probably the keynote's own slides, not verified). Browser window pulls back to a wide stage shot. |
| 62.8 - 64 | Hard cut (62.76 to 63.08) to grey card, blurred word "anywhere." |
| 64 - 66 | Black card, bokeh blur, tagline "Browse at the speed of thought." revealed word by word with blur focus-in. |
| 66 - 72.3 | Starfield, then the Comet logo (white) holds. Last 3.2 s are silent. |

The structure is a triple: (1) a promise in text, (2) four feature proofs in screen recording, each introduced by a one-line verb card ("Ask more", "Understand more", "do more than ever"), (3) tagline and logo.

## Shot count and rhythm
- Distinct hard cuts at scene threshold 0.3: 4 (3.24, 8.2, 8.6, 50.4). At 0.1: 10 (3.2, 8.2, 8.6, 16.08, 20.6, 21.44, 29.32, 30.48, 50.4, about 63.0).
- Shots (threshold 0.1): 11. Average shot: 72.3 / 11 = 6.6 s. Longest single take is the 21 s run from 29.3 to 50.4 (with inside-frame typing and scrolling), then the 20 s Jensen/stage section.
- Why low counts: most changes are soft (blur dissolves, morphs, push-ins, window rises) so hard-cut detection undercounts. By eye there are about 17 editorial beats, most 2 to 4 s for text cards and 8 to 12 s for demos.
- Rhythm: slow-medium. Text cards short (about 2 s), demos long (8 to 20 s). Pace never speeds up; the energy comes from content, not cut rate.

## Caption style
- Cards: editorial serif, light weight, sentence case (not caps). Dark grey-green on cream, light grey on black for the end. Mostly centred or left of a graphic. Words blur in and out (depth-of-field focus pull). No word-by-word karaoke; phrases appear as a whole line with a blurred reveal.
- Emphasis comes from size and blur, not colour. Only the verb changes ("Ask", "Understand", "do more").
- Functional label: monospace, uppercase, in a rounded off-white pill at lower centre (`TOGGLE ASSISTANT HOTKEY: ⌥ A`). It looks like a UI tooltip, so it reads as part of the product.
- No subtitles for speech.

## Motion graphics
- Persistent orb: a sphere that grows, changes colour (teal, red, dark) and in the voice scene becomes a particle ring. It links all scenes.
- Rolodex word list with heavy depth-of-field blur and slow vertical scroll.
- Dust-dot particles on cream behind the first text.
- Blur-focus text reveals.
- Browser window shown as a floating card with soft shadow, entering from the bottom edge or pulling back to a wide shot.
- Zooms: crop into the active region (map, assistant panel), then pull out to show the full window.
- Cursor kept visible and slightly larger than life.
- Glitch-fringed logo morph at the start; flash transition at 8.2 to 8.6.

## Sound, music, silence
- Stereo, constant bed at about -22 to -16 dB RMS (mean -19.2 dB, peak 0 dB). Likely music plus UI sounds. I did not isolate stems.
- Peaks at 2 s (logo hit), 28 to 30 s, 36 to 38 s and about 40 s (voice-mode click).
- Silence: 0.82 s at 64.22 to 65.04 s (just before the tagline), then 3.19 s at 69.14 to 72.33 s (logo tail). The tagline lands on a gap.
- Level drops to about -25 dB during the voice and Jensen section (44 to 62 s), so it feels calm.

## Framing and camera
- Everything is flat 16:9 with no real camera. The "camera" is digital: push-ins and crops of screen capture, windows sliding, one pull-back to wide.
- Product windows sit centred on cream with generous empty space. Text cards are centred or offset left with large margins.
- Screen capture is clean (curated content, scripted typing). Typing speed is slightly faster than real.

## Ending and CTA
- No spoken or written CTA, no URL on screen in the frames checked. Tagline "Browse at the speed of thought." on black with bokeh, then starfield, then the logo. Silence for the last 3 s. The CTA is in the video description and the product page, not the film.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. Typed text as the voice. They show the idea by typing a prompt and streaming the answer. We can type the founder's inner monologue over phone footage in a notes-app or messages-style box ("Day 9. Pitch in 4 hours. I am fine.") at slightly faster than real speed, with the cursor visible. Cheap, reads without sound, and the typo-fix beat is a comedy tool.
2. Parallel verb cards between scenes. "Ask more / Understand more / do more than ever" is one repeated frame with one word changed. For ZAB use a fixed card with a changing verb: "Panic more. Ship anyway." Sentence case serif on a flat colour, about 2 s each, blur-in. It gives rhythm and a joke without a new shoot.
3. Functional label as lower-third. The monospace pill (`TOGGLE ASSISTANT HOTKEY`) looks like part of the screen. Use the same for the countdown: `T-MINUS 03:12:44` or `HEART RATE: NOT GREAT`, uppercase mono, rounded pill, lower centre, held 2 to 3 s. It is deadpan, so it fits comedy of nerves.
4. Digital push-in then pull-out on one long take. They hold long takes (up to 21 s) and move by cropping to the active spot, then pulling back. With one phone take, crop 130 to 160% onto the face or the shaking hand, then ease out to the full frame to reveal the setting. Keeps the real footage and avoids jump-cut fatigue.
5. Silence before the punchline. 0.8 s of dead air before the tagline, then 3 s of silence at the end. In our series cut audio to nothing for about 0.8 s before the nerves punchline and for the final countdown number, then hit the sound again on the next episode's open.
6. One recurring motif object. Their orb returns across scenes. Our equivalent is the countdown number or a single prop (the same mug, the same clock) that persists in every episode and morphs with the day count. It makes the series feel designed and gives the motion designer one asset to animate.
7. (Caution, do not copy) Their 0 to 3 s is a logo sting with no hook. Our series should open with the face or the countdown number plus one line in the first second.

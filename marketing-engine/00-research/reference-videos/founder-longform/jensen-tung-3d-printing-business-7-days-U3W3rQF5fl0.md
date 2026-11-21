# Reverse-engineering: "I Tried Starting A 3D Printing Business In 7 Days" (Jensen Tung)

Study only. Local, private. Media is git-ignored in `../media/`. Do not republish or re-upload any of it.
Purpose: our Video Editor and Motion Designer bots reuse the techniques, not the content.

## Source and real metadata (yt-dlp, pulled 2026-11-20)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=U3W3rQF5fl0 |
| Creator | Jensen Tung |
| Views / likes / comments | 2,469,375 / 36,823 / 916 (the brief said 2,469,304 views: the count moved) |
| Uploaded | 2025-01-15 |
| Duration | 898 s (14:58) |
| Format | 1280x720 (720p cap), 23.976 fps, AV1 + Opus. 16:9 horizontal. No creator chapters. |
| Outlier | 10.2x (channel median 241,000 views, from the brief) |
| Sponsor | HubSpot (about 3 s sting at 0:16). Printer is an affiliate link (Bambu Lab A1). |

Transcript: none. YouTube captions returned HTTP 429 on every retry (watch script, yt-dlp, curl), and
whisper was not allowed. This breakdown is frames only plus on-screen text. Day-card times are
read from sampled frames, so treat them as +/- 2 s. No quotes beyond burned-in captions.

## Method and tools

- `yt-dlp` 720p merged to mp4. `hyperframes measure cuts` for every cut (JSON in
  `../measure/U3W3rQF5fl0.cuts.json`). ffmpeg contact sheets: 0.125 s steps for 0-3 s, 0.5 s for 0-8 s, 3 s for 0-60 s,
  10 s for the whole film, 1-2 s lower-left crops to find day cards. `silencedetect` for silence.
- `drawtext` is not compiled into this ffmpeg, so sheets carry no burned-in labels.
- Caveat: `measure cuts` missed one soft dissolve at about 2.3 s in the hook (blurred cross-fade from the
  Spider-Man print to the printer interior). Its count is therefore a floor.

## Cut data (hyperframes measure cuts)

| Metric | Value |
|---|---|
| Cuts / shots | 296 / 297 |
| Average shot | 3.02 s |
| Median shot | 2.50 s |
| Shortest | 0.08 s (a flash frame at 23.6-23.7 s) |
| Longest hold | 27.4 s, 665.2-692.6 (11:05-11:33), the one calm reaction scene |
| Shots under 1 s / under 2 s | 35 / 110 (37% of shots are under 2 s) |
| Cuts per minute | 38, 30, 20, 18, 31, 20, 21, 16, 16, 21, 14, 10, 16, 12, 13 |

Pacing shape: densest in minute 1 (38 cuts, the hook plus the Day 1 intro) and minute 5 (31, the research
and first-print stretch), then it slows to 10-16 cuts/min as the film turns to payoff and lessons.
The next-longest holds are all talking-head: 12.2 s (13:14), 11.7 s (13:47), 11.1 s (14:47), 10.8 s (14:13).
Rule of the edit: b-roll and screens cut every 1-3 s; only a person talking or one human reaction
is allowed to hold past 8 s.

## Hook (first 16 s)

- Words (all burned-in captions, no creator speech transcribed): "This is a 3D PRINTER. Or as some may
  call it, A MONEY MACHINE. And with one [printer], I'm going to try to start a 3D PRINTING business
  in 7 DAYS."
- Visual, shot by shot (from sheets):
  - 0.0-2.3 s: macro of a Spider-Man bust being printed, black background, nozzle lit. Caption "This is a" then
    "3D PRINTER" (yellow keyword) bottom centre.
  - 2.3-4.3 s: soft dissolve to a warm top-down shot of a printer. A huge flat green "$" grows to "$$$"
    over the machine while "A MONEY" then "MACHINE" appears in yellow. This is the poster frame.
  - 4.3-7.5 s: hard cut to the creator in a white room, printer behind him, black tee. He says the promise.
    "3D PRINTING business", "In 7 DAYS" in yellow.
  - 7.5-14.5 s: fast b-roll (nozzle, filament spools), then screenshots of other creators' money-claim videos
    ("$100,000", "$18K") as proof the category pays.
  - 14.5-16.3 s: he holds up a phone with the same green "$$$" graphic on it, an echo of 2.3 s.
- Why it works: the first 4 s sell the object with no face, the next 3 s state a hard-numbered promise
  (7 days), the green $$$ is the only saturated colour in the frame, and nothing waits for a logo or intro.
  The payoff of "money machine" is deliberately ironic; the ending subverts it.

## Structure beat by beat (times approximate, no transcript)

| Time | Beat | Look |
|---|---|---|
| 0:00-0:04 | Cold open: Spider-Man print | Macro, black, 2 captions |
| 0:04-0:16 | Promise + proof others make money | Talking head, b-roll, screenshots, $$$ phone |
| 0:16-0:19 | HubSpot sponsor sting | White card, animated logo, 3 s |
| 0:19-1:30 | DAY 1: pick the printer, browse models | "DAY 1" small lower-left card; black long-sleeve; store pages, MakerWorld site |
| 1:30-5:00 | Learning to print: test parts, Oreo, Lego, nozzle swap | Hand macros, slicer screens, timing table; fastest cutting (31 cuts/min at minute 4) |
| ~5:00 | DAY 3 card | Failed-print close-ups (rough vase wall) |
| ~6:40 | DAY 4 card | Grey sweater; "Orchid Vases" title, market research, Fusion 360 and Make My Vase sites |
| ~9:50 | DAY 5 card (large, lower third) | Prints the vase, tests it on a real orchid with a ruler |
| 11:05-11:33 | The only long hold: a woman in a hat looks at the orchid and the vase and smiles (read as the first customer) | 27 s, no cuts, near-silent room tone (short 0.4-0.5 s gaps at 11:10, 11:14, 11:17, 11:19) |
| ~11:50 | DAY 6 card | Green pot vs glass vase comparison shots |
| 13:00-14:20 | Lessons in a hoodie in his office: "1. Takes Advantage of 3D Printing", "2. Intangible Value" | Full-frame text over b-roll, then a white paper-texture graphic (black lattice object, name keychains) |
| 14:20-14:48 | Ledger recap | Orchid photo with Revenue $15.00 (green), then red costs: filament $6.38, printer $489.00, 4 rolls $63.96, then a red total $544.34 |
| 14:48-14:58 | Final talking head in light-grey sweater by the printer | Hard cut to black, no end-card in the sampled frames |

Note: there is no on-screen "DAY 2" or "DAY 7" card in my samples (I could miss a 1-2 s card). The film uses
5 cards across 7 promised days, so the counter is a landmark device, not a strict calendar. Inference from
frames (no transcript): the result is a small first sale ($15) against a $489 printer, an honest net loss.

## Caption and text style

- Hook only: burned-in captions, bottom centre at about 8% from the bottom, bold geometric sans (Montserrat/Poppins
  class), one line, 2-4 words at a time, phrase pop (not word-by-word karaoke). White sentence case for
  filler words, YELLOW ALL-CAPS for the keyword ("3D PRINTER", "MONEY MACHINE", "7 DAYS"). Soft drop shadow, no box.
- After 0:16 there are no running captions at all. The body relies on his voice and on-screen labels only.
- Day cards: "DAY N", white bold uppercase, lower-left, small on Day 1 (about 3% of frame height) and large on
  Day 5-6, with a soft shadow, over a shot already in progress (never a separate title card).
- Lower-third labels: "Orchid Vases" (white, bold, left of the head on a talking-head frame), "MakerWorld",
  "Fusion 360", "Make My Vase" (large white words on top of the screen recording naming the tool).
- Lessons: "1. Takes Advantage of 3D Printing" centred white, mid-weight, over blurred printer b-roll.
- Ledger: left-aligned white labels, right-aligned numerals: green for money in, red for money out; the
  total ($544.34) is one huge red number alone on the paper texture.

## Motion graphics

- Flat neon-green "$" and "$$$" pop-in/scale over footage (hook, 0:16, thumbnail echo).
- HubSpot sting: dots assemble into the logo; white card, about 3 s.
- Screenshot inserts: Bambu store, MakerWorld model pages, slicer timing table, orchid product photo; each 1-3 s with
  a small scale push so a static page still moves.
- Paper-texture explainer cards (lessons, ledger) with items entering one at a time.
- No heavy kinetic type, no zooms on faces, no stock transitions beyond the soft dissolve at 2.3 s.

## Sound

- Continuous music bed under voice, sparse (few silence gaps at -40 dB over 15 min: 195 s, 343 s, 396 s, 616 s, and the
  4-5 short ones during the 11:05 reaction).
- The 11:05 reaction is the only place the bed drops to room tone: the quiet is the emotional beat.
- Not verified without a transcript: whether the hook captions are voice-over or music-only. Audio was only checked for silence gaps.

## Framing and camera

- Creator: locked-off medium close-up, eye-level, soft key light, shallow depth, shelf of sneakers behind him at his
  desk set. Printer stays in frame in the intro and the ending, as a visual anchor.
- Outfit change per film section (black tee, black long-sleeve, grey sweater, hoodie, light grey sweater): read as
  one outfit per day or per chapter, which makes the time jump feel real without any caption.
- B-roll: macro hands, nozzle, top-down printer, slow rack focus; screens cropped tight and cut quickly.
- No handheld or phone footage; clean, tripod-and-cinema-camera look. Opposite of our iPhone look, so only the
  structure transfers.

## Ending / CTA

- Ends on a lesson talk and the ledger, then a final 11 s talking head and a cut to black. No visible end card,
  next-video prompt or subscribe ask in the sampled frames. The links and sponsor go in the description.
- Ledger reveal at 14:20 is the closing punch: a small green number then a large red number.

## Steal for ZAB (technique, not content)

1. **Product-first cold open, then a hard-numbered promise by second 5.** Open on our agent doing something
   in the first 2 s with a two-line caption ("This is a / sales agent"), then cut to Devin on camera stating
   "N days left" before 0:08. Do not delay the promise with an intro.
2. **One saturated accent graphic that repeats.** A single colour ($$$ in neon green) used at 2.3 s and echoed at
   0:16. For ZAB, pick one accent (a countdown number or revenue figure) and reuse the same pop-in each time money
   or the day count appears.
3. **Yellow-keyword captions in the hook only.** Phrase-pop, bottom centre, white filler plus a yellow
   ALL-CAPS keyword; then drop captions for the body. Our iPhone vertical edit can keep the captions longer, but
   keep the one-word emphasis rule.
4. **Day card as a small lower-left label laid over a shot already running.** "DAY 5" in white bold, no black
   title card. For ZAB use "N DAYS LEFT" in the same slot, larger when the stakes are higher (as Day 5-6 does).
5. **Pace by content type.** B-roll/screens every 1-3 s, talking head allowed 8-12 s, and exactly one 25 s hold
   for the human reaction (first sales call, the "yes"). Plan one unbroken reaction beat per episode, with the
   music bed dropped to room tone.
6. **Money ledger as the closing graphic.** A paper-white card, revenue in green, costs in red, then one big total.
   For ZAB build a recurring end-card showing real revenue vs. spend so far; it makes the series cumulative and lets
   a failing day still end on a clean, honest number.
7. **Name-the-tool lower thirds on screen recordings.** Large white word on top of the screen capture ("Fusion 360"):
   good for our agent-run steps (CRM, mail, calendar) so viewers know what the agent touched.

## Gallery files

- Poster: `../gallery/U3W3rQF5fl0.jpg` (the $$$ MACHINE frame at 3.4 s, 960x540, 46 KB)
- Preview: `../gallery/U3W3rQF5fl0.preview.mp4` (the first 60 s, the hook plus the sponsor sting plus Day 1
  intro, the densest-cut stretch with 38 cuts; 540p h264 + aac, 5.2 MB)

# Jake Tran: "Everything Wrong With The Night Epstein "Died"" (JZVBOeIOL3c)

Study only. The topic is dark; this note takes the form, never the content. Media stays local in
`media/` (git-ignored) and is never republished.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
- URL: https://www.youtube.com/watch?v=JZVBOeIOL3c
- Platform / bucket / form: YouTube, `retention-longform`, long (24:14)
- Creator: Jake Tran (1.85 M subscribers per yt-dlp)
- Uploaded: 2026-09-04
- Views 1,487,916 · likes 18,533 · comments 2,000 (yt-dlp caps the comment count display) · like rate 1.25 %
- Creator median views 219,000 (from the pick brief, not re-checked) -> **outlier_x 6.8** (1,487,916 / 219,000)
- File: 1280x546 (2.35:1 letterbox), 24 fps, AV1 source, 720p-class download

## Hook (0-7 s)
- Words: **not available.** YouTube returned HTTP 429 on every caption fetch (yt-dlp and curl, four tries),
  and the watch skill found no captions with `--no-whisper`. Everything below is from frames, the cut data
  and the audio gap check. Treat all "what is said" as unknown.
- Visual: black frame for 0.58 s, then a stylised 3D night establishing shot (airport terminal, red-lit
  control tower, city skyline, blue-teal grade). A small typed-on stamp in the lower right reads
  "July 6, 2019 Teterboro Airport, New Jersey". Tiny centred credit "ALL OUR ANIMATIONS ARE MADE BY HUMANS"
  and a `@jaketran` watermark sit bottom left on every frame. At about 3.5 s a slow push-in on the tower.
- No title card, no face, no channel intro. The first 7 s are a place plus a date: a cold open that
  starts the timeline at once. By 7.3 s the cut rhythm has begun (shots of 3-5 s).

## Structure, beat by beat (timestamps from frames; chapters not in the metadata)
| Time | Beat | What the edit does |
|---|---|---|
| 0:00-0:07 | Cold open: date + place stamp on a 3D establishing shot | Black, stamp types on, push-in |
| 0:07-0:56 | Cast set-up in 3D scenes: boardroom, motorcade, toast, cell | One new location every 3-5 s; cutaway to a handwritten-note macro (yellow-lit paper, red underline) |
| 0:56-1:00 | Plane-window scene ends in a **glass-shatter transition** | Frames at 0:56 and 0:59 are the two biggest cut scores (107, 113) |
| ~1:00 | **Numbered chapter title, "1. CONSPIRACY ..."**, typed on over a blurred legal document | Yellow condensed caps, letter-by-letter; document is the evidence for the claim |
| 1:00-~5:30 | Charges and early timeline, interleaved with evidence graphics | 3D re-enactment, then a real document, then re-enactment |
| ~4:00-6:00 | Clock-stamped night timeline (lower right "10:00PM", "10:39PM"), security-camera frames (REC-style "PLAY", date, time) | The stamp re-anchors the viewer at each hop |
| ~6:20-6:40 | Typewriter/terminal reveal of a press-release header ("FOR IMMEDIATE RELEASE ..." typing) then the clean document | Type-on to document is a mini three-beat payoff |
| ~7:00 | Fake news-ticker lower third ("BREAKING ... NEW DETAILS ...") over a 3D scene | Borrows a broadcast look for tension |
| ~8:00-9:00 | Real news-article screenshot with yellow highlight on the key sentence; CRT monitor wall; 3D guards react | Claim, then proof highlighted, then re-enactment |
| ~9:30-12:30 | Evidence build: orange-fabric macro shots, officer reaction faces, parked-van scenes, news anchor clip | Inserts real clips with a tiny source credit lower right |
| ~12:40 | Chapter card **"THE AFTERMATH"** (serif, white caps, over a dark 3D cell) | Second form of title: serif block caps, not typed on |
| ~12:45-17:00 | Aftermath: scattered fabric macros, an expert in a picture-in-picture webcam box (logo bottom right) | Expert picture-in-picture keeps the talking head small over B-roll |
| ~17:00-21:00 | Opposing voices: podcaster and politician clips, courtroom sketch, newsroom 3D | Alternating "who says what" short clips; each carries a source credit |
| ~19:00-23:00 | Document dissection: yellow highlighter plus red circle on "lied on official forms ...", autopsy sketch pages, a torn-paper quote card ("PETECHIAL HEMORRHAGES...") | Pull-quote on torn paper over blurred document |
| 23:00-24:10 | Anchor/commentary clips, slower: two holds of 28 s and 20 s | Cuts slow to 7 s per shot as the argument lands |
| ~24:12 | Ends on a commentator mid-sentence, no on-video outro | End screen is likely YouTube's; none in the file |

Pattern: **claim -> typed-on text or document -> highlighted proof -> 3D re-enactment -> next claim.**
The evidence always appears as a real (blurred then sharpened) document with a highlight, never as a bare
statement.

## Cut data (from `measure cuts`, saved in `measure/JZVBOeIOL3c.cuts.json`)
- **335 cuts, 336 shots** over 1,454.3 s (the HyperFrames CLI took 14 min on this AV1 file).
- Average shot **4.33 s**, median **3.30 s**, longest hold **29.24 s** (at 1196.1 s, a commentary clip).
  Shortest 0.08 s (single-frame flashes).
- 30 shots under 1 s, 78 under 2 s, 21 over 10 s. Nine shots are flagged "continues" (the cut returns to an
  earlier camera set-up). 16 "not_cuts" are light flashes and fast moves, ignored.
- Cuts per minute fall across the runtime: 20 in 0:00-1:00, 71 in 1:00-5:00 (3.4 s average), 80 in
  10:00-15:00 (3.75 s), 53 in 15:00-20:00 (5.7 s), 36 in the last 4 minutes (7.1 s). The video is fastest in
  the first five minutes and slows where it needs talking-head argument.
- Busiest minutes: about 22 cuts per 60 s at 3:25-4:25, 3:20-4:20 and 0:40-1:40.
- Real consecutive-frame reads (2 fps) of 0-6 s and 54-60 s confirm the two cut types: hard cut at the
  scene change, and a transition-driven change at 0:56-0:59 (glass shatters into the chapter title).

## Caption style
- **No burned-in speech captions.** The video has no word-by-word or phrase subtitles for the voice track.
- Text is a graphic layer instead:
  - Date/place stamp: white, sentence case, light sans, bottom right, short type-on or fade (hook).
  - Clock stamps ("10:00PM"): large white, lower right, appears on each timeline hop.
  - Chapter title: yellow, condensed heavy caps, lower left of centre, **letter-by-letter type-on**, small
    outlined-in-dark shadow, numbered ("1. ...").
  - Section card ("THE AFTERMATH"): white heavy slab-serif caps, right side, no typing.
  - Quote card: black slab-serif caps on a torn white paper strip, centred.
  - Source credit: tiny grey text bottom right on every real-footage clip.
  - Persistent `@jaketran` watermark bottom left.

## Motion graphics
- Real documents are shot as if lit on a desk, with a heavy vignette, then a **yellow highlight sweep**
  and sometimes a **red hand-drawn circle** around the key phrase.
- Document-to-3D bridges: blurred pass, focus pull to sharp text, then cut back into the scene.
- Fake CRT / security camera overlay with corner brackets, date, time and "PLAY".
- Terminal type-on (green mono, scanline glow) before a document reveal.
- Broadcast lower third and ticker ("BREAKING ...") used as a fake news beat.
- Glass-shatter transition at 0:56-0:59 into the first chapter title. 3D house-style shots do the heavy
  lifting; the animation credit line says it is human-made.

## Sound, music, silence
- The track was not transcribed. An `ffmpeg silencedetect` pass (-50 dB, 0.5 s minimum) found no gap, so the
  audio is a continuous voice and music bed with no designed silence beats. The channel says it licenses its
  music from a stock library (link in the description). Specific SFX (whoosh, hit on the shatter) were not
  checked by ear and are not claimed here.

## Framing and camera
- 2.35:1 letterbox (cinematic), locked at 24 fps. Mostly 3D virtual camera: slow push-ins, low angles,
  macro on objects (hands, fabric, the number "220" on a door, a handwritten note), over-the-shoulder
  re-enactments, security-camera POV. Colour grade splits by scene: cold teal for night/jail, warm yellow for
  paper, orange accents on the hero prop.
- Real clips (news, podcast, expert) are cropped into the same letterbox, vignetted and given a small
  credit, so they feel part of the same film.

## Ending / CTA
- No spoken or on-screen CTA in the final 40 s of the file; the video ends on a news-anchor clip mid-sentence
  (two long holds of 28 s and 20 s). The CTA and links live in the description (paid-course pitch, membership
  link, merch of other channels). Do not copy the long tail.

## What retention editing is doing here (the useful part)
1. A **new visual every 3-4 s** for the first five minutes (71 cuts in 4 minutes), then slower as trust builds.
2. Every claim gets an **on-screen proof object** (document, article, camera frame) within the same beat.
3. **Re-anchoring stamps** (clock, date, numbered chapter) tell the viewer where they are in the timeline.
4. **Section cards** at about 1:00 and 12:40 reset attention; a **type-on** before a reveal builds a mini
   suspense beat.
5. Speed varies with the job: fast for narrative, slow holds for expert argument.

## Steal for ZAB (our footage: iPhone, "N days left" founder vlogs, nerves comedy, first sales calls)
1. **Date/place stamp cold open.** Open on black, then the iPhone shot of the real location with a small
   type-on stamp, "Day 41 of 120 · Austin, my kitchen table · 6:12 AM". No intro card, no logo. Works as
   a countdown anchor in 2 s.
2. **Re-anchoring clock stamp.** For every first-sales-call day, put a large lower-right time ("2:00 PM",
   "2:07 PM") on each hop. Same device Tran uses for the night timeline; it makes a chaotic day readable.
3. **Typed chapter titles in a single accent colour.** Number the days or calls ("1. THE FIRST NO") as
   yellow-or-brand condensed caps typing on over a blurred screen-grab of the real artefact (CRM, Stripe,
   inbox). Reuse our accent colour, not his yellow.
4. **Evidence beat for every claim.** When the founder says "we booked three calls", cut to the real
   calendar/screenshot with a highlighter sweep and a red hand circle. Shot as a screen record with a vignette
   so it reads as an object on a desk.
5. **Cut-rate shape.** Hold about 3.3 s median for the first 3-5 minutes of a long video (or the first 15 s
   of a short), slowing to 6-7 s for the talking, "here is what I learned" stretch. Our shorts can borrow the
   first-minute count: about 20 cuts a minute.
6. **Tiny source credit and constant watermark.** For any third-party clip or screenshot, a small grey source
   line lower right keeps rights honest and looks documentary. Pairs with the repo rule that every asset has
   a rights line.

## Caveats
- No transcript, so hook words, narration structure and any audio cues are unverified.
- Beat timestamps beyond the cut data and the 0-6 s / 54-60 s frame reads are from a 20-second contact
  sheet, so they are good to about 20 s.
- Preview is a 60 s highlight of 0:40-1:40 (cold-open tail, glass-shatter transition and first chapter
  title, busiest cut stretch). The media and previews stay private.

# Did I yap too much? (@coldcallingonly): real cold call, one take, word captions

Study only. Local and private. The media file stays in `media/` (git-ignored). Techniques are
copied, never the content.

## Source and metadata

| Field | Value |
|---|---|
| URL | https://www.tiktok.com/@coldcallingonly/video/7634554489244060958 |
| Platform / form | TikTok, vertical short |
| Title | Did I yap too much? #sales #aiwebsites #fyp #coldcalling |
| Creator | coldcallingonly |
| Views | 2,600,000 (yt-dlp `view_count`, pulled 2026-11-20) |
| Likes | 149,400 (like rate 5.75 %) |
| Comments / reposts | 1,776 / 7,690 (yt-dlp) |
| Uploaded | 2026-04-30 |
| Length | 168.37 s (video and audio both 168.37 s) |
| Creator median views | 23,450 (from the pick brief, not re-checked) |
| Outlier | 110.9 x (2,600,000 / 23,450) |
| Video file | 1080x1920 HEVC, 30 fps (`bytevc1_1080p` stream) |

Files:
- Media: `media/7634554489244060958.mp4`, info: `media/7634554489244060958.info.json`
- Cuts JSON: `measure/7634554489244060958.cuts.json`
- Poster: `gallery/7634554489244060958.jpg`, preview (first 60 s): `gallery/7634554489244060958.preview.mp4`

Pull gotcha: the default `bv*+ba` merge picked a 540p video and a separate audio stream that is
303 s long (the real audio is 168 s), so the merged file ran 303 s with wrong sound. I rebuilt the
file from the 1080p video stream plus the audio of the combined `download` format. If you re-pull,
use `-f bytevc1_1080p_405641-0` for video and `-f download` for audio, and check that
`ffprobe` shows the same duration on both streams.

## Verdict in one line

Zero edit. One 168 s take of a real call, carried by a persistent title card, one-word-at-a-time
captions and the comedy of a calm man selling to a stranger. The skill is in what the captions and
the title card do, not in the cutting.

## Cut data (HyperFrames `measure cuts`, frame accurate)

- Cuts: 0. The only entry, at 168.333 s (frame 5050), is the end of the video stream. Not a cut.
- ffmpeg scene detection at threshold 0.06 on a 240 px copy also finds nothing before 168.333 s.
- Shots: 1. Average shot 168.37 s, median 168.37 s, longest hold 168.37 s (the whole video).
- No punch-ins, no jump cuts, no speed ramps, no cutaways. The frame drifts a little because the
  phone is propped or handheld, and he leans and moves in and out of frame (about 1:58 to 2:13 he
  leans back and the head shrinks), but nothing is re-framed in the edit.
- Pace therefore comes from audio and captions, not from cuts: roughly 2 to 3 caption words
  each second, a new word every 0.3 to 0.5 s.

## Hook (0 to 3 s)

- Visual, 0 to 1.5 s: hand over mouth, eyes on something off-screen, phone loose in the other hand.
  A man deciding whether to dial. This is the "nerves" beat and it is a real beat, not acting.
- Title card is already there on frame 1 and never leaves (see captions): the stake plus a
  scoreboard.
- Audio: silence for the first 1.6 s (silencedetect, below -35 dB), then the business name said
  aloud (caption appears at about 1.5 s), then "Hi" at about 2.8 s as the call connects. The hook
  is the stake on screen while nothing is said, then the first word of the call.
- Words in the hook: the shop name and "hi". The title card carries the promise
  ("COLD CALLING BUSINESSES UNTIL I MAKE $100K").

## Structure, beat by beat (times from 1 s caption sampling, so plus or minus 1 s)

| Time | Beat | What you see and hear |
|---|---|---|
| 0:00 to 0:03 | Cold open | Hand on mouth, silence, name of the shop, "Hi". Title card fixed on top |
| 0:03 to 0:20 | Opening pitch | He talks fast into the phone, one hand moving. Captions run word by word with yellow on a few words |
| 0:20 to 0:40 | Phone shown | He turns the phone toward himself and reads it. First long pause stretch around 0:33 to 0:35 (silence 1.6 s) |
| 0:40 to 1:00 | The offer and the number | The free first version and a monthly price (a "$150" caption near 0:43 to 0:50), the "Booksy" page and "website" talk (0:54 to 1:06). Gaps of 1 to 1.7 s where the prospect answers |
| 1:00 to 1:24 | Objection and booking talk | Booking app, payments, "Monday" scheduling and "midday" |
| 1:24 to 2:00 | Longer middle | Subscription, payment processor, "expensive", membership, customers. Longest speech stretch, caption words fastest |
| 2:00 to 2:32 | Scheduling | He leans back, then grabs the phone and settles a Monday time. "Alright" repeated |
| 2:32 to 2:48 | Ending | Two words of goodbye, he looks down at the phone and the video simply stops at 2:48.37. No outro, no CTA |

The hashtag title "Did I yap too much?" is the comment bait: the captions and the length make
the viewer feel the talking, and the question invites an answer in the comments (1,776 comments).

## Caption style

- Two layers, both burned in and constant.
- Layer 1, title card, top, centred, three lines: "COLD CALLING / BUSINESSES UNTIL / I MAKE $100K".
  All caps, bold geometric sans, white with a dark soft outline and shadow. "$100K" is green. Under
  it, two small lines: "*real sales pitch" and "Profit: $2130/$100,000" with the two amounts in
  green. This is a running scoreboard: the number is the series hook.
- Layer 2, spoken words, lower middle at about 70 % of frame height, centred, one word at a time.
  Heavy condensed all-caps display type (Bangers or Anton family look), white with a thick black
  outline and a drop shadow. Yellow marks emphasis words, roughly one word in five or six
  ("PHONE", "GONNA", "MONDAY", "BERTO", "WEBSITE", "MEMBERSHIP", "CUSTOMERS"), chosen on the
  speaker's stress, not on keywords alone.
- Both sides of the call are captioned in the same style, in the same position, so there is no
  speaker label. The viewer follows by voice.
- Never more than one word on screen. No animation visible on word change (hard swap), no
  scale pop, no box.
- Size: the caption is about a third of the width of the frame, readable on a phone with sound off.
  The title card is smaller than the spoken word, so the eye goes to the word.

## Motion graphics

None beyond type. No lower thirds, no emoji, no screen inserts, no stickers, no progress bar,
no b-roll. The title card does not change during the 168 s, including the profit number, so
the number is the same in every frame of this episode.

## Sound

- Real phone-call audio on speaker plus his own voice, no music bed. silencedetect at -35 dB
  finds about 28 pauses of 0.4 to 1.9 s in the first 110 s alone, which means the track drops to near-silence between
  speech and no music fills it.
- The pauses are the comedy. Long gaps (1.2 to 1.9 s at 0:13, 0:17, 0:33, 0:41, 0:58, 1:34)
  are where the prospect thinks, and the captions are blank for those gaps, so the viewer sits
  in the awkward quiet with him.
- Phone-speaker timbre against close mic voice separates the two sides without any graphics.

## Framing and camera

- Phone selfie camera, portrait, propped at about chin height and a little below the face, so
  we look up slightly. Face in the upper-middle of frame, sweater logo in the lower third (the
  caption covers the logo area, which is fine).
- Plain bright room, off-white wall, one picture frame, a dark chair back. Nothing to clean up.
- Natural light, no ring light, no lav mic. He holds a second device in hand and sometimes raises
  it to read from. Hands move all the time (hand on chin, over mouth, pointing). The performance
  is the "nerves" read: calm voice, restless body.
- He wears the same plain sweater and a pearl chain the whole video, one take, so there is no
  continuity risk.

## Ending and CTA

- No CTA. The call ends on a booked Monday time, he looks at the phone, and the video stops. The
  final frames hold on a neutral face. The "profit" counter on the title card is the follow bait.
- The video ends on the last spoken word and about 1 s of him looking down. There is no loop
  point and no outro card.

## Steal for ZAB (technique, applied to our footage)

1. **Title card as scoreboard, from frame 1 to the end.** Three lines of stake plus a small
   live number line ("Day N of 100, revenue $X / $Y" or "Calls made: 4, sales: 0"). Keep it
   fixed through a whole clip and update it per episode. It does the work of a hook when the
   first seconds are quiet. Use one accent colour (green for money) on only the numbers.
2. **Open on a silent nerves beat, not on a line.** Our founder footage should start 1 to 2 s
   before the first word: hand on mouth, phone in hand, deciding. Keep the real silence, put the
   title card over it, and cut in the first spoken word at 1.5 to 3 s. Do not trim the
   hesitation out.
3. **One-word-at-a-time captions with yellow on the stressed word.** Template: condensed heavy
   all-caps sans, white, thick black outline, centred at about 70 % height, one word per swap, yellow
   on the word the speaker leans on (not on every noun). Time the swap to the voice, hard swap,
   no pop. Auto-caption then hand-pick the yellow words.
4. **Keep the dead air on a real sales call and caption nothing in it.** When the prospect
   pauses, leave the picture and the sound alone for 1 to 2 s. The blank caption slot is the
   joke. Only trim pauses over about 2 s; cut them with a clean hard cut, not a crossfade.
5. **Caption both sides of the call in the same style.** No speaker tags or bubbles. Use the
   voice difference (speaker audio against close mic) to separate them. Saves a graphic system and
   keeps the founder's look the same in every clip.
6. **A long take is allowed when the pacing is carried by captions and the title card.** For a
   first-sales-call scene we can run 60 to 120 s uncut if the beat structure inside it moves
   (ask, objection, price, booking) and the captions never stop. Test with a title that is a
   question the viewer answers in the comments ("Did I yap too much?"). Our "N days left"
   counter can be the scoreboard line.

## What not to copy

- The "$100K" claim and the "Profit: $2130" line are his numbers. Ours must be real and approved
  by Devin before any post. A person approves every public post.
- Do not use real shop, owner or prospect names from a recorded call. Any real call we record
  needs consent for recording and for posting, and a person approves the post.
- The hashtag set (#fyp, #sales) is generic; skip it.

## Caveats

- No transcript tool was available (watch scripts run with `--no-whisper` and TikTok has no
  captions), so the beat table comes from the burned-in captions sampled at 1 s. Times are
  plus or minus 1 s and some words are missed between samples.
- I did not listen to the audio. "No music" is inferred from the silence data, not heard.

# Reverse-engineering: "24h Inside a $30M Silicon Valley AI Startup with No Employees"

Study only. Local, private. Media is git-ignored in `../media/`. Do not republish or re-upload any of it.
Purpose: our Video Editor and Motion Designer bots reuse the techniques, not the content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=OpsGJaijG10 |
| Creator | Will Phillips (61,500 subscribers) |
| Views / likes / comments | 412,265 / 7,637 / 298 (the brief said 412,262 views: the count moved) |
| Uploaded | 2026-05-22 |
| Duration | 1109 s (18:29) |
| Format | 1920x1080, 25 fps, AV1 video + AAC 44.1 kHz. 16:9 horizontal. |
| Channel context | About 6.4x the median of the channel's last 30 uploads (median 64.5K views, from the brief) |
| Chapters (creator-made, 9) | 0:00 vision, 1:46 daily life, 3:18 scaling autonomy, 4:08 SF networking, 7:17 growth and go-to-market, 9:33 infrastructure partners, 11:55 agent performance, 14:26 GPU supply, 17:25 advice for solo founders |
| Category | People & Blogs. No tags. |

Transcript source: YouTube captions returned HTTP 429 on every retry, so the transcript is a local
whisper.cpp pass (`ggml-base.en`, free, on this machine, no API). Wording is approximate. Names
and brand spellings are taken from on-screen text where I could see it.

## Method and tools

- `yt-dlp` best <=1080p. `ffmpeg` scene detection `select='gt(scene,0.3)',showinfo` (canonical),
  repeated at 0.12 as an upper bound. Key frames at 0, 1, 2, 3 s, every chapter start and about
  30 more points, viewed as contact sheets.
- Audio: `silencedetect` (-45 dB, 0.7 s) and per-20 s RMS from `astats`.
- Inset-frame detection: left-edge luma every 0.5 s (black margin = inset B-roll frame).
- `drawtext` is not compiled into this ffmpeg, so frames carry no burned-in labels.

## Hook (first 3 s)

- Words (a founder soundbite, played as voice-over from t=0): "I'm talking to a f***ing computer
  and it literally will not fix that bug and I'm like, what am I doing with my life? I'm going to
  build an AI that builds companies ... a thousand companies ... and the dream got really big."
  (0:00 to 0:23)
- Visual: nothing on screen matches the words. 0 to 2.3 s is a calm, static, golden-hour shot of the
  bay through cypress trees, in a rounded-corner inset on black. 2.3 s is a wide glass-sunroom
  interior with the founder at a desk. 4.6 s is a top-down shot of the same desk. 6.8 s is the first
  talking head: the founder on a leather couch, full-bleed. The speaker's face is held back for 6.8 s.
- Why it works: a swearing, self-doubting confession lands over a serene frame. Comedy of
  contrast (panic voice, peaceful picture) plus a big promise ("a thousand companies") in 23 s.
  No logo, no title, no host yet. Audio starts at full level on frame 0.

## Structure beat by beat

| Time | Beat | What the edit does |
|---|---|---|
| 0:00-0:23 | Cold open A: founder confession | 3 silent inset establishing shots (2.2 s each), then couch interview. Music bed up (RMS about -23 dB). |
| 0:23-0:45 | Host VO sets the stakes | "Everyone is building an AI... only a handful are at the fringe." Cutaways to Ben at work, a second soundbite ("investors love a really ambitious project") over street and whiteboard shots. |
| 0:45-1:09 | Premise | "Going behind the scenes with the founder of Polsia." Soundbite about the mission. Vintage stock film insert at 1:02 under "VCs pitch his AI agent". |
| 1:09-1:23 | The question | "He just closed a $30M seed round... goal is the first one-person billion-dollar company... can he actually pull it off?" Kinetic "one person" word over a monitor shot at about 1:18. |
| 1:23-1:43 | Payoff soundbites + host to camera | "Anyone can do this", "AI has leveled the playing field." Host selfie intro at 1:35. |
| 1:43-1:46 | Title card | "INSIDE Polsia", big white text placed behind foreground beams. |
| 1:46-3:18 | Daily life of a founder | "Wednesday 7:00AM" stamp, host selfie walking up the hill, founder in the house, a jog, "8:00AM". |
| 3:18-4:08 | Scaling autonomy | Interview on "Boost" (long-run agents), then drive into the city. |
| 4:08-7:17 | SF networking | Street walk, bump into an investor, coffee and croissant gag, arrive at partner office. "9:30AM" stamp. |
| 7:17-9:33 | Growth and go-to-market | Strategy meeting (PR, fundraising story). Host VO bridges with a tell: "that was exactly where we were headed next". |
| 9:33-11:55 | Infrastructure partners | Interview with a partner founder. Name lower-third plus "12:30PM" stamp. |
| 11:55-14:26 | Agent performance | Sit-down two-shot (static, no cuts for 30 s at a time), whiteboard background. |
| 14:26-17:25 | GPU supply challenge | Small subtitles on the hinge lines, "Partner 3/3:" speaker label. |
| 17:25-18:23 | Advice for solo founders | Skyline B-roll, founder's closing advice, host and founder walk-out. Last line: "stay lean, stay solo, and go get them". |
| 18:23-18:29 | End | Golden Gate sunset inset B-roll. No end card, no spoken subscribe CTA seen or heard. |

Rule of thumb in this edit: the host VO names each next chapter in one sentence, then cuts to a new
place and a new clock stamp. The video is a day on a clock, not a topic list.

## Shot count and rhythm

- Scene detection at 0.3: 128 cuts, 129 shots. Mean 8.6 s, median 2.4 s, longest 112.8 s (a static interview, 12:27 to 14:19).
  33 shots under 2 s, 95 under 5 s, 15 over 20 s.
- At 0.12 (more sensitive, catches whip pans and exposure shifts): 273 cuts, 274 shots, mean 4.05 s,
  median 2.1 s, longest 35.8 s.
- Two modes:
  - Cold open (0 to 106 s): 40 cuts at 0.3 (48 at 0.12), one cut every 2.2 to 2.6 s.
  - Body (106 to 1109 s): 88 cuts at 0.3, one every 11.4 s. Interviews are held long, with cuts only for angle swaps and cutaways.
- Montage bursts cut every 2.0 to 2.4 s with no uneven gaps (for example 138 to 158 s, 285 to 301 s,
  468 to 484 s, 570 to 597 s). That is one cut per bar on a roughly 110 to 115 bpm bed.
- Roughly 19% of runtime (about 213 s, 26 runs) sits in the rounded inset frame, in bursts of 3 to 16 s.
  Cuts per minute: 22 in minute 0, 19 in minute 1, then 11, 5, 12, 4, 1, 7, 3, 12 (0.3 threshold).

## Caption and text style (no karaoke captions in this video)

- Interview subtitles: tiny (about 1.5% of frame height), plain white, sentence case, regular
  weight neo-grotesk (Inter or Soehne-like), no outline, no box, no animation, one short line,
  placed lower-centre or lower-right near the speaker. Only on selected hinge lines:
  "What's going on?" (3:18), "makes Polsia possible." (14:26), "Like, it doesn't make any sense to me."
  (15:49), "How's it going on the GPU side?" (15:26). Not word-by-word, not every line.
- Clock stamps: lower-left, about 5% from the left and bottom. "Wednesday" in semibold,
  "7:00AM" below it in regular, tight tracking, white. Later stamps are one line: "8:00AM", "9:30AM",
  "12:30PM". Each appears on the first shot of a new scene and holds about 3 to 4 s.
- Name lower-third: name in semibold condensed (for example "Christophe Ploujoux"), role line below in
  regular, smaller ("Founder, Blaxel"), white with a soft shadow, placed beside the subject, not centred.
  Used once per guest on first appearance, with a clock stamp next to it.
- Speaker label: "Partner 3/3:" in the same small lower-left style.
- Titles and key words: very large white semibold sans, tight tracking, sentence case or caps
  ("INSIDE", "Polsia", "one person"). The title words sit behind foreground objects, so beams
  partly cover them. "one person" appears once, on the exact words in the VO.

## Motion graphics

- Almost none. No lower-third animation beyond a fade, no charts, no screen recordings seen in sampled frames.
- The one designed move is the depth-aware title (text between the subject and a foreground beam).
- Inset frame: B-roll is scaled to about 96% and rounded on black. It reads as "recap or montage" against the full-bleed live footage.
- Camera moves are the motion: whip pans between locations, push-ins on desk shots, a top-down drone-style overhead.

## Sound, music and silence

- Never silent. No gap longer than 0.7 s at -45 dB across 18 minutes. A continuous music bed or room tone.
- Level plan: loud in the cold open (RMS about -23 dB for 0 to 100 s), ducked under dialogue
  (about -30 to -26 dB) for the interviews, with brief lifts at montage runs (about -22 dB at 7:40 and
  11:40). Integrated loudness is about -29 LUFS with a 7.6 LU range, so it is a quiet, dialogue-first mix.
- Music hits land on cuts in the montage bursts. Transcript shows a `[MUSIC]` section at 7:54 to 8:04.
- Soundbites are used as audio-leads: the next speaker's voice starts before the picture changes (a J-cut feel).
- Ironic stock: a vintage film clip at 1:02, with the stock watermark left visible.

## Framing and camera

- Two looks, kept apart on purpose:
  1. Live (full-bleed): a wide-angle handheld selfie style from the host's own camera (strong
     lens distortion, face close, background wide), plus locked-off interview two-shots with a window or
     whiteboard behind. Warm light, orange wood and white walls.
  2. Cinematic inset (rounded corners on black): static or slow shots, overheads, skyline, car, door
     number "556", sunsets.
- Interviews are shot twice: a wide two-shot and a tight single, cut between them for rhythm.
- Subjects sit off-centre with room to look into. Host selfies put his eye line at the upper third.
- Colour is warm, high contrast, golden hour. It reads as one grade across both looks.

## Ending and CTA

- No end card. No spoken CTA. The last line is the founder's advice ("stay lean, stay solo, and go get
  them"), then a 6 s sunset inset shot. The description holds the plug. The viewer is left on a mood, not an ask.
- Watch-time design sits earlier: a 9-chapter bar (chapters feed the YouTube chapter UI) and a cold open that promises the question "can he pull it off?".

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)

1. **Confession-over-calm cold open (first 10 s).** Play the funniest, most honest nerves line in
   the founder's own voice from frame 0, over three 2.2 s quiet establishing phone shots (empty desk,
   window, coffee). First face at about 6 to 7 s. For vertical, shrink to 0, 2, 4 s shots and show the
   face by 5 s. The mismatch between panic voice and calm picture is the joke.
2. **Clock stamp as the countdown device.** Lower-left, small, white: "Day 12" bold on line one,
   "7:00AM" regular on line two (add "T-18 days" when relevant). Show on the first shot of each scene
   for 3 s. This replaces chapter cards. A HyperFrames overlay: one component with two text props, fade
   in 0.3 s, fade out 0.3 s.
3. **Two visual grammars.** Phone footage full-bleed and handheld for live moments. Cutaways,
   recaps and "nerves montage" in a rounded inset (about 4% margin, 24 px radius, black). Montage
   bursts cut every 2.0 to 2.4 s on the beat. The Editor bot gets a `broll-inset` preset.
4. **Depth title on one keyword.** One big white semibold word or phrase per video act, placed
   between the subject and a foreground edge (doorframe, monitor, shoulder). Needs a simple matte or a
   split-left/right layout. Only the key phrase ("one person" is the model): word timed exactly to the VO word.
5. **Ironic stock punchline.** A 1.5 to 2 s public-domain vintage clip dropped on a nervous line
   (an old bank teller on "I just emailed the investor"). Use only clips we have rights to. Do not copy
   their watermarked licensed clip.
6. **Tiny subtitles on hinge lines only.** Not word-by-word. White, regular weight, no box, one line,
   lower area, 4 to 6 lines per video: the punchlines and the numbers. For phone-length vertical, raise size to
   about 3.5% of frame height for legibility, keep the restraint.
7. **Dialogue-first audio.** Music never drops to silence (no gap over 0.7 s). It sits about 7 dB
   louder in the cold open and montage bursts and ducks about 7 dB under speech. Let the next clip's
   audio lead the cut by about 0.3 s.

## Cautions for translation

- This is an 18-minute 16:9 interview doc shot by a crew with a cinema camera, wide gimbal and
  drone-style overhead. Our footage is a daily vertical phone clip, so shrink scale: the structure and
  grammar carry over, the rhythm in Cold Open applies to the first 6 to 10 s only.
- Cut counts at 0.3 undercount soft cuts and jump cuts inside talking shots, so read the 0.12 count
  (274 shots, mean 4.05 s) as the upper bound.
- Transcript is whisper `base.en`, so names and phrases can be off by a word.

## Key frames (tracked, under 200 KB each)

Folder: `24h-inside-30m-ai-startup-no-employees-frames/`

- `hook-00s-landscape-inset.jpg`: 0 s, inset establishing shot while the confession plays.
- `hook-03s-wide-interior.jpg`: 3 s, wide interior, founder at desk.
- `vintage-stock-insert-0102.jpg`: 1:02, ironic vintage stock insert.
- `kinetic-one-person-0118.jpg`: 1:18, "one person" key word over a monitor shot.
- `title-behind-foreground-0144.jpg`: 1:44, title words behind foreground beams.
- `timestamp-lower-left-0147.jpg`: 1:47, "Wednesday 7:00AM" stamp, host selfie look.
- `lower-third-name-1156.jpg`: 11:56, name lower-third plus "12:30PM" stamp.
- `subtitle-whiteboard-1526.jpg`: 15:26, tiny subtitle on a hinge line.

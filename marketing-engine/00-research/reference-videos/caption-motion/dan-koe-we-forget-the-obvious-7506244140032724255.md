# Dan Koe: "we forget the obvious sometimes" (one take, no cuts, caption-only)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.tiktok.com/@thedankoe/video/7506244140032724255 |
| Creator | Dan Koe (@thedankoe), TikTok |
| Views / likes / comments / reposts | 2,300,000 / 143,300 / 1,001 / 8,447 |
| Like rate | 6.2 % of views (organic-looking) |
| Upload date | 2025-05-19 |
| Duration | 27 s (27.87 s file), 576x1024, 30 fps, HEVC + AAC (TikTok served only a 540p-class stream) |
| Creator median views | 64,750 (from the pick brief, not re-checked) |
| outlier_x | 35.5 (2,300,000 / 64,750 = 35.5) |
| Bucket | caption-motion |
| TikTok description | "we forget the obvious sometimes" (the post title says nothing about the content) |

## Hook (0-3 s)
- Words: "Give yourself two to three months. Most people quit because they don't realize that..." The first line is a **prescription with a number**, not a greeting. It promises a time frame and implies a reason to stay.
- Visual: a man alone in a parked car, phone on the dash or mount, face centred, white tee, soft cloudy light. **0.00 s is a held-mouth frame** (he looks off lens, mouth closed, no lower caption yet). The lower caption pops in by about 0.25 s as he starts to talk. The white top line "give yourself 2-3 months" is on screen from frame 1.
- The top line is a **standing title**: it stays for the first ~5.3 s (gone between 5.2 and 5.4 s, checked with a crop diff), longer than the spoken words it repeats. A viewer who scrolls in late still gets the promise.
- Strongest hook frame: t = 1.0 s (title plus first lower caption together). Used as the poster.

## Structure, beat by beat (times from 0.5 s frame samples plus silence data; words read off the burned-in captions)
| Time | Beat | Lower caption (yellow) |
|---|---|---|
| 0.0-0.25 | Cold open, mouth closed, title already up | none |
| 0.25-4.3 | Hook, set-up | "most people quit because they don't realize that" |
| 4.3-8.4 | The claim | "2-3 months of having no idea what you're doing" (title drops out at ~5.3 s) |
| 8.4-10 | The reframe | "is a feature not a bug" |
| 10-12 | Reassure | "that's how it's supposed to be" |
| 12-15 | Raise the stakes | "you're supposed to be overwhelmed when you're learning something new" |
| 15-17.3 | Same idea again, shorter | "it's not supposed to be comfortable" |
| 17.3-19.8 | Set up the test | "when you're doing something that you've never done before" |
| 19.8-24.3 | Condition | "if you don't know what you're doing after a week of starting to do it" |
| 24.3-26.3 | Turn | "that doesn't mean you should quit" |
| 26.3-27.9 | Landing line | "that means you're a beginner" |

Format of the argument: promise, name the pain, flip it ("feature not a bug"), restate it in three short ways, then land the thesis on the last caption. The title and the final caption bookend a single idea.

## Cut data
Source: `measure/7506244140032724255.cuts.json` (HyperFrames `measure cuts`, v0.9.72).
- Cuts: **0**. Shots: **1** (27.87 s). Average, median and longest hold are all 27.87 s.
- Cross-check: `ffmpeg select=gt(scene,0.03)` returned one hit (the caption pop-in at the start), none after. Consecutive frames at 2 fps over the whole video show the same car, same crop, same lighting, the only change is his face and the caption text. No punch-in, no zoom, no jump cut, no insert.
- Takeaway: **all of the pace comes from the caption changes**. A new caption state lands every 1.5-5 s (11 caption states in 27 s, about one per 2.5 s). The footage itself is a locked frame.

## Caption style
Two layers, never in the same zone.
1. **Top title (hook line).** Small white sans (Instagram/TikTok default "Classic"-style text feel), lowercase, no outline, centred at about 20 % down the frame (y ~ 200 of 1024), one line, ~30 px cap height at 576 wide. Static. Disappears hard at ~5.3 s (no animation seen at 30 fps).
2. **Lower caption (speech).** **Bold high-contrast serif (Playfair / Didot feel, bold weight), lowercase, yellow fill (#F5D90A area) with a thick black outline and a slight drop edge.** Centred at about 80 % down the frame (y ~ 830-870), over his white tee, so the yellow-on-white is carried only by the black outline. 1-3 lines. **Phrase by phrase**: the whole phrase appears at once and holds for the length of the spoken clause; no word-by-word reveal, no karaoke highlight, no bounce. The type size changes with the line: longer phrases are smaller, short ones ("that means you're a beginner") are bigger, so it fits one clean block each time.
- Emphasis: **none**. Same yellow, same weight throughout. No keyword colour, no size pop. Emphasis comes from his voice, not the type.
- Safe zone: face untouched; both layers sit outside the face. The caption crosses his chest only.
- Why it looks "native": it looks like a TikTok in-app text style, not a template, so it reads as a person's raw post.

## Motion graphics
None. No cards, no icons, no arrows, no zoom, no transitions. The only "motion" is hard swaps of the caption text (about 11 swaps) and the title dropping out once at ~5.3 s.

## Sound, music, silence
- Mean volume -26.3 dB, peak -4.2 dB: quiet, close-mic phone audio with little processing. No loud compression.
- Pauses below -40 dB (measured with `silencedetect`, 0.15 s minimum): 1.38-1.62, 3.84-4.01, 23.01-23.16, 24.34-24.58, 26.10-26.32 s; slightly longer pauses at -35 dB at 8.13-8.50, 21.44-21.83, 24.27-24.59 s. These are breaths, not cut gaps. They line up with caption changes (8.4 s "feature not a bug", 24.3 s "that doesn't mean you should quit"), so **the beat before a key line is a real pause on the take, which the caption change then underlines**.
- No music bed or SFX detectable in the metrics; treat as none.
- Transcript: the watch skill (`--no-whisper`) found no captions or transcript. The words above come from the burned-in captions in the frames; they may not match every spoken word.

## Framing and camera
- Selfie view from the driver's seat of a parked car: vertical 9:16, locked (phone mount or propped), no hand shake. Head in the centre third with a lot of dark headliner and a visible sun-visor warning label above, passenger window to the right.
- Eye line is **not to the lens most of the time**: he often looks down and to the side, eyes closed on stress words, as if thinking out loud. It reads as honest and unpolished, not performed.
- Soft overcast daylight, no ring light. The colour grade is the phone's default.

## Ending and CTA
- No CTA, no end card, no sign-off, no "follow". The last caption is the thesis ("that means you're a beginner") and the video ends within about 1.5 s of it. Ends on the thought, loop-friendly, which helps replays and shares (8,447 reposts).

## Steal for ZAB (techniques, applied to our footage)
1. **Run a locked iPhone selfie with zero edits and let the caption do the pace.** For the daily "N days left" video, one take in the car or at the desk is enough: change the lower caption every 2-3 s on each clause. 11 caption states in 27 s held 2.3M views here, so we do not need b-roll to start.
2. **A standing top title with the promise and a number** ("47 days left. First sale or I stop."), in plain white lowercase sans, on frame 1 and held for the first ~5 s, then dropped. Frame 1 carries the stakes even before the audio starts. Put the day count in this slot every day, so it also acts as the series stamp.
3. **Lower caption: bold serif, yellow fill, thick black outline, lowercase, one clause per card, 80 % down.** Our dark-brand fix: keep the yellow for ZAB captions only and never mix it with other colours, so the type itself becomes the identity.
4. **Write the script as caption cards.** One idea per card, 4-8 words, a short flip phrase on its own card ("is a feature not a bug"). For us: "I got ghosted twice today" / "that's the first sale" style. Keep a short pause on the take before each flip so the card swap lands on a breath.
5. **Open with a closed-mouth beat and let the caption pop at ~0.25 s.** A frame of nervous silence before the first word suits our comedy-of-nerves tone and gives the first caption a clean entrance.
6. **End on the thesis line and stop.** No outro, no "see you tomorrow". For ZAB the last card can be the day count or the result of the call, which sets up the next episode.
7. (Optional contrast) Use this as the **control version** for A/B tests: same footage with and without the standing title, or with one keyword in a second colour, to see if emphasis adds anything to a pure-caption format.

## Artefacts
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/7506244140032724255.mp4`
- Cuts JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/7506244140032724255.cuts.json`
- Poster: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/7506244140032724255.jpg` (frame at 1.0 s, 51 KB)
- Preview: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/7506244140032724255.preview.mp4` (whole video, 540x960, h264+aac, 1.6 MB)

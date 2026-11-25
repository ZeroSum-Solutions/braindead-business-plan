# The Diary Of A CEO: "CHOOSING THE RIGHT LIFE PARTNER" (stacked split-screen hook card, speaker-coded captions)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/shorts/eMnyT7e1F_8 |
| Creator | The Diary Of A CEO (YouTube Short, podcast clip) |
| Views / likes / comments | 6,353,289 / 263,604 / ~8,000 (the pick brief said 6,352,408 / 263,568: same data a few hours older) |
| Like rate | 4.15 % |
| Upload date | 2026-10-01 |
| Duration | 135.0 s, 608x1080, 30 fps, AV1 + Opus source |
| Creator median views | 244,000 (from the pick brief, not re-checked) |
| outlier_x | 26 (6,353,289 / 244,000 = 26.0) |
| Bucket | caption-motion |

Note: this is a 2:15 Short, not a 60 s one. Titled "CHOOSING THE RIGHT LIFE PARTNER" but the on-video hook card says "HOW IT FEELS TO LOSE MILLIONS OVERNIGHT". Title and hook card promise different things; the card is what a viewer sees.

## Hook (0-3.9 s)
- Visual: the 16:9 two-camera interview is rebuilt as a **stacked vertical split**. Host on the top half, guest on the bottom half, each in his own room with his own light. A **white rounded box with heavy wide all-caps black type** sits on the seam between them: "HOW IT FEELS TO LOSE / MILLIONS OVERNIGHT". Two lines, centred, about 85 % of frame width. It is the biggest text in the video by a wide margin.
- A small **role tag** with a hand-drawn curved arrow points at the guest: "WeWork Co-Founder" (white bold, two lines, in the empty wall space top-right of the bottom half). It is not there at 0.0 s; it is there by 1.0 s. It tells you who he is without a lower-third.
- Hook words are the card, not speech. The card reads as a feeling-question ("how it feels to ..."). The first spoken-word caption ("Gave us") appears at ~3.5 s, at the seam where the card sat. So the card holds from 0 to about 3 s, then yields to speech captions.
- Both men are already in motion (host gesturing, guest looking down, then smiling) so the first frame has two faces and no empty air.

## Structure, beat by beat (timestamps from measure cuts and frames; text read off the burned-in captions)
| Time | Beat | On screen |
|---|---|---|
| 0.0-3.9 | Stacked hook | Split screen, white hook card on the seam, "WeWork Co-Founder" tag + arrow |
| 3.9-6.2 | Guest answers | Cut to full-frame guest, medium. Caption "15 days to pay", "take everything" (white). Story beat: a money deadline |
| 6.2-10.5 | Host question | Cut to full-frame host. Captions in **gold**: "You described", "lost everything", "waking up", "night crying". A **"Like" sticker** with a cursor appears under the caption (blue outline at first, yellow after the click) |
| 10.5-12.5 | Guest | White captions: "First time", "crying", "and I said" |
| 12.5-14.4 | Guest, slight reframe | Same speaker, new crop |
| 14.4-24.5 | Guest story (10 s hold) | Captions in white, 1-3 words at a time: "me cry", "you're going", "we have that", "we said you'd" |
| 24.5-54.7 | Story runs on | Three long holds (8.9 s, 8.2 s, 13.1 s) with a tight / medium swap between them. Captions only. Contains the money details and his wife |
| 54.7-72.8 | Longest hold (18.1 s) | One medium shot, he gestures, captions only |
| 72.8-110.6 | Four holds (9.5, 3.8, 8.7, 15.8 s) | Mid-story, captions only |
| 110.6-111.5 | Micro jump cut (0.87 s) | Same framing, pose change |
| 111.5-125.9 | Punch-in | Tight on his face for 14 s: "and the moment", "broke" (the emotional turn) |
| 125.9-128.3 | Pay-off line | Tight: "now I was happy" |
| 128.3-130.0 | Reaction shot | Host, hands clasped, smiling: "I knew that", "on Rebekah" |
| 130.0-135.0 | Close | Tight guest, laughing: "which means", "a foundation", "a real partner", "and", "anything". Ends mid-sentence on the laugh |

(Names in captions come from the frames, "Rebekah" is the guest's wife. The story's content is not what we are studying.)

## Cut data
Source: `measure/eMnyT7e1F_8.cuts.json` (HyperFrames `measure cuts`, 30 fps).
- Hard cuts: **19** at 3.87, 6.23, 10.53, 12.53, 14.43, 24.5, 33.37, 41.6, 54.67, 72.77, 82.27, 86.1, 94.77, 110.6, 111.47, 117.23, 125.9, 128.3, 129.97 s. That gives **20 shots**.
- Average shot **6.75 s**, median **5.42 s**, longest hold **18.1 s** (54.67-72.77), shortest 0.87 s (110.6-111.47).
- Pace is two-speed. The first 15 s has 5 cuts (average ~3 s) to establish both speakers and the question. From 14.4 s to 110 s there are only 8 cuts (average ~12 s): the viewer is asked to sit with one voice. Cuts then speed up again for the ending (5 cuts in the last 20 s).
- The tool reports no `not_cuts`, so the punch-ins are caught as hard cuts here (different from the Ali Abdaal clip where the animated push-in was missed). They are **jump-cut punch-ins**: an instant crop change between two cameras / crops, with no animated zoom.
- The cut points land on speaker changes (6.23, 10.53, 128.3 are host/guest swaps) and on emotional changes (111.47 onward goes tight for the "broke" line).

## Caption style
Three separate text systems.
1. **Hook card** (top): wide extended all-caps heavy grotesque, black on a white rounded rectangle with a small corner radius and tight padding. Two lines, centre-aligned. Appears at 0 s. Visible about 3 s.
2. **Speech captions** (lower-middle): bold geometric sans (Inter/SF Pro Semibold feel), **sentence case**, white, with a soft dark shadow and no box or outline. Size is modest: about 3 % of frame height per line, i.e. much smaller than the hook card. They sit about 62-66 % of the way down the frame, over the chest/lower face edge, centred. **1-3 words per caption**, replaced as each phrase is spoken (phrase-by-phrase, not word-by-word, no per-word highlight inside a phrase). Words per second is high; there is no stray line or second row.
3. **Speaker colour code**: the **guest's** speech is white. The **host's** speech is **gold/yellow** (~#F5B731). That is the "single gold highlight": it marks who is talking, not which word matters. It makes a speaker swap readable even with sound off.
- Emphasis words are not otherwise styled. No capital shouting, no scale pop, no emoji.
- Safe zone: the face is never covered. The caption band is below the chin in most framings; the hook card sits on a seam where no faces are.
- **Role tag**: small white bold sans (two lines) + hand-drawn curved arrow. One use only.

## Motion graphics
Very little, all of it small and each with one job.
- Split-screen assembly at the start (the main trick).
- Hook card pops in at 0 s and cuts out at ~3 s (no long animation).
- Role tag with a hand-drawn arrow (draws in or pops in within the first second).
- **"Like" sticker** (6.2-10.5 s): a UI-style button with a thumbs-up and a small mouse cursor that "clicks"; the outline turns from blue to yellow. It sits under the host's gold caption, so it reads as the host's line. It is the whole CTA. There is no end card.
- No B-roll, no zooms, no logos, no screen inserts.

## Sound, music, silence
- Mean volume -19.2 dB, peak -4.0 dB (podcast-clean, not hot).
- **28 pauses of 0.3 s or more below -40 dB** (longest ~1.0 s at 59.4 s; several around 0.5-0.8 s). The speech is not tightened. Breaths and beats stay in, and that is part of why the emotional story lands.
- I could not separate a music bed or sound effects with the free tools in this pass. Music and SFX are **not determined** (nothing in the metrics suggests a bed; treat as none).
- Transcript: YouTube captions were rate-limited (HTTP 429) and the watch skill with `--no-whisper` returned none. Text above is read from the burned-in captions in the frames.

## Framing and camera
- Two-camera studio interview (two rooms, two lights, shallow depth), reframed from 16:9 to 9:16. Host room: warm bookshelf. Guest room: grey wall with a sconce. Cool vs warm separates the two people at a glance.
- In full-frame shots the speaker is centred with head in the top third; there are medium (hands on table) and tight (face fills frame) crops. The cut between crops is instant, 1.2-1.5x jump.
- Reaction shot of the host (128.3 s) is used once at the emotional peak, not as a rule.
- Eye line: off-lens (talking to the host), so it is an overheard conversation, not direct address.

## Ending and CTA
- No spoken CTA, no end card, no logo, no subscribe plug at the end. The only CTA is the in-line "Like" sticker at ~7-10 s.
- The last 5 s is a tight shot of the guest laughing ("a real partner ... and anything"). The video ends on his laugh, mid-sentence. Closing on an emotion, with no resolution card, is the loop device.

## Steal for ZAB (techniques, applied to our footage)
1. **Feeling-question hook card on the seam of a stacked frame.** Build the first 3 s as two stacked images: top = founder on iPhone talking, bottom = the thing that scares him (the email draft, the Calendly slot, the sales-call screen). White rounded box, heavy wide all-caps type: "HOW IT FEELS TO MAKE MY FIRST SALES CALL". Add "DAY 47 / 47 LEFT" as a small tag below it. The card takes the biggest type size of the video; everything else is small.
2. **Role tag with hand-drawn arrow in the first second.** For ZAB, "FOUNDER · 47 DAYS LEFT" with the arrow at the speaker. Do the same on a prospect: "REAL CUSTOMER?" with arrow. Cheap, no lower-third.
3. **Speaker colour code.** White = the founder. Gold = the other voice: the prospect on the call, the AI agent's answer, the text on the lead's reply. A viewer follows a two-voice sales call with sound off, and one colour is the only extra styling needed.
4. **Small 1-3 word chunk captions, sentence case, no box, at 62-66 % height.** Our footage is a handheld iPhone close face: put captions below the chin, keep them small so the nerves (face) stay the visual. Reserve the big all-caps for the hook card only.
5. **Jump-cut punch-in at the emotional turn.** Shoot wide and hold it for long stretches (8-15 s), then cut to a 1.3x crop on the one line that matters ("they hung up") and hold 10+ s there. Use a 0.9 s micro jump on a pose change. This hides edits in one-take footage without animated zooms.
6. **In-line Like/Follow sticker with a cursor click, mid-video, under a spoken line.** About 7 s in, 3-4 s long, outline turns yellow on the click. It replaces an end card; the ending stays on the story. Match its brand colour to the gold used for the second voice.
7. **Leave the breaths in.** The clip keeps 28 pauses over 0.3 s. For "comedy of nerves" the silence before the answer is the joke. Cut dead air only above ~1 s.

## Artefacts
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/eMnyT7e1F_8.mp4`
- Cuts JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/eMnyT7e1F_8.cuts.json`
- Poster: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/eMnyT7e1F_8.jpg` (frame at 1.0 s)
- Preview: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/eMnyT7e1F_8.preview.mp4` (0-60 s: hook, speaker swaps, Like sticker, tightest cut density; 540p)

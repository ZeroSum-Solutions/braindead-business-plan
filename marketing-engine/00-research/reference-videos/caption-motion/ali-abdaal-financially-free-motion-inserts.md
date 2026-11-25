# Ali Abdaal: "How much money do you need to feel financially free?" (motion inserts on a plain talking head)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/shorts/_HI_QPwLlGw |
| Creator | Ali Abdaal (YouTube Short) |
| Views / likes / comments | 114,366 / 1,656 / 24 |
| Upload date | 2026-10-08 |
| Duration | 93.5 s (94 s in metadata), 608x1080, 25 fps, AV1 + Opus source |
| Creator median views | 19,000 (from the pick brief, not re-checked) |
| outlier_x | 6 (114,366 / 19,000 = 6.0) |
| Bucket | caption-motion |

## Hook (0-3 s)
- Words: "How much money do you actually need to feel financially free?" It is a plain question in the first breath. No intro, no greeting. He is already talking at frame 1.
- Visual: he sits to one side of the frame, leaning on a chair arm, on a desk with a shelf behind him. The question is also a **title caption** at the top: "How much money" in warm yellow serif with small sparkle glyphs, then "do you actually need to feel financially free?" in white (with "financially free" tinted pale blue). It types on word by word in sync with his voice, over the first ~2.5 s. A grey-to-transparent gradient at the top of the frame sits behind the title so it reads on any background.
- Note: the hook caption is bigger and prettier than the spoken-word captions. The title carries the topic. The lower captions carry the speech.

## Structure, beat by beat (times from frames; captions read off the frames)
| Time | Beat | On screen |
|---|---|---|
| 0.0-3.0 | Hook question | Yellow/white serif title types on at the top. Small lower caption starts ("Oh,") |
| 3.0-6.5 | Section 1 label | Big pink/coral spaced caps card "MATH SIDE", then it swaps to "MATH SIDE / The 4% Rule" in an oval glow badge |
| 6.5-12 | 4% rule setup | Title shrinks to "The 4% Rule". Icon + label "Safe investments" pops in at the right. A second icon "Safely withdraw 3%-4%" pops in at the left and a hand-drawn squiggle line draws between the two (an icon pair) |
| 12-21.9 | Worked example | Top shows "$1,000,000 Investment" (gold serif number, white label). "Growth - 7%/year" and "Withdraw - 4%/year" lines stack under it as he says them. The number $40,000 appears with a hand-drawn yellow oval and a small curl arrow from "Investment" |
| 21.9 | Jump cut | Same framing, new pose. Top graphic swaps |
| 22-34 | Compounding | The $40,000 stays; a **counting number** rolls: $40,000 to $99,980 (blurred mid-roll digits seen at ~48 s as "$2,313,801") |
| 36-47 | Number lands | "$2,500,000 Investment" over "$100,000" in an oval glow badge, with a curl arrow joining them |
| 54.0 | Jump cut + section 2 | Graphic scrolls up and out. Coral card "FEELING SIDE" appears, then "Financial freedom is not a reality, it's actually a feeling" (phrase caption, "a feeling" in yellow) |
| 58-70 | Wealth counter-example | A cut-out collage (a rose-headed figure on a pink blob) with a red pill "+$10,000,000". Three more small icons sprout from it, each joined by a squiggle line (icon cluster). Title changes to "Requirement" |
| 75.4 | Jump cut + push-in | Graphics fly up and out. Over ~0.4 s (about 10 frames) the frame scales up to a tight crop. Stays tight, no graphics, for about 9 s while he makes the human point |
| 82.4 | Jump cut inside the push-in | Pose change, same tight crop |
| 85.1 | Punch-out | Back to the wide frame; "Financial Freedom" title slides in |
| 86-91 | Recap list | Three words stack top-left with squiggle bullets: "Maths" (green), "Making Money" (blue), "Investing" (yellow) |
| 90.8 | Jump cut + close | List slides out. "Mastering your psychology around money" types on, in white/blue/yellow, with "Financial Freedom" sliding off at the right edge. No CTA, no end card. It ends on his face |

## Cut data
Source: `measure/_HI_QPwLlGw.cuts.json` (HyperFrames `measure cuts`, v0.9.72).
- Hard cuts reported by the tool: **3** at 21.92 s, 54.04 s, 90.84 s. That gives **4 shots**: 21.92 s, 32.12 s, 36.80 s, 2.65 s.
- Average shot 23.4 s, median 27.0 s, **longest hold 36.8 s** (54.04-90.84).
- Caveat: the tool treats the push-in as a move, so it does not list the 75.4 s jump cut, the 82.4 s jump cut or the 85.1 s punch-out. I found those by ffmpeg scene scores plus consecutive frames (`ffmpeg select=gt(scene,0.04)` on the lower half, then looked at the frames). Counting those, the video has about 6 edit points and the longest uninterrupted wide stretch is 54.04-75.4 s (21.4 s).
- `measure events`: 2 cuts, 0 flashes, 111 "changes" (these are caption word changes and graphics), longest still hold 1.36 s.
- Takeaway: **the footage is nearly one take. The pace comes from graphics changing every 1-3 s, not from camera cuts.** A new graphic, card or caption state lands about every 2 s.

## Caption style
Two separate caption systems, never mixed.
1. **Speech captions (lower third, over his chest).** Small Poppins-style geometric sans, bold-ish, mixed case (sentence case, with commas and full stops kept). Dark text on a soft white rounded pill. Placed at about 63% down the frame, centre-aligned, 1-4 words at a time. **Phrase by phrase, not word by word, but with a word-level highlight**: the word being spoken is dark and bold, the words not yet said are pale grey. So the line "reads itself" left to right while the line stays still. Numbers and key words get no extra colour here (the colour is saved for the top titles).
2. **Title and graphic captions (top third).** A warm serif display face (Fraunces/Recoleta feel) in a pastel palette: butter yellow, coral/pink, pale blue, mint green. Section cards are spaced caps ("MATH SIDE", "FEELING SIDE"). Support text is a smaller white sans. Emphasis words ("money", "financially free", "a feeling", "money" at the close) switch to a colour, not to a bigger size. Text types on or fades in with a slight blur. It leaves by scrolling up or sliding sideways, never by cutting.
- Safe zone: everything sits in the top 30% or the lower 40%. His face (centre of frame) is never covered.

## Motion graphics (the craft worth studying)
- **Title card as chapter marker**: a big pastel word card (MATH SIDE / FEELING SIDE / Requirement) swaps the whole top zone and tells the viewer where the argument is.
- **Icon pair + drawn squiggle**: two small round icons, one at each side, with a hand-drawn line that draws itself between them. Used for "safe investments" and "safe withdraw", then reused for the $10M collage, then as bullets on the recap list. One motif, three jobs.
- **Counting number card**: a gold serif number with a white label under it. The number rolls with motion blur, then locks. A hand-drawn oval and a curl arrow circle the number that matters.
- **Stacked lines that appear as he says them** ("Growth - 7%/year", then "Withdraw - 4%/year"): each line lands on its spoken word.
- **Glow oval badge** around a title that is just arriving (soft glow, thin outline). It reads as "new information".
- **Cut-out collage** (a serif-era paper-cut figure on a colour blob, with a red price pill) for the "ten million" beat. This is the only place with image content. It is a joke-sized visual, not B-roll.
- **Exit motion**: graphics fly up and off the top, which doubles as a transition into the push-in at 75.4 s.
- Gradient plate: the top 30% of the frame darkens to grey so pastel text has contrast. This keeps the footage and the type apart.

## Sound, music, silence
- Mean volume -15.3 dB, peak -0.5 dB (loud, close mic). No gap longer than 0.3 s below -40 dB: the speech was tightened so there is almost no air.
- I could not separate a music bed or sound effects with the free tools in this pass. Treat music and SFX as **not determined** (nothing audible in the metrics, so assume none or very low).
- Transcript: YouTube auto captions were not reachable in this run, and the watch skill had no captions with `--no-whisper`. The text above comes from the burned-in captions in the frames.

## Framing and camera
- Locked-off vertical phone-style frame, 608x1080. He sits low-centre; the head is in the middle third. There is a shelf and a plant behind him, a white desk in front. A plain background with a bit of depth.
- Only one move: the animated push-in at 75.4 s (about 1.3x), held for about 9 s, then a hard punch-out at 85.1 s. It is placed on the most personal point ("people need to feel safe", "even if someone has tens of millions"). The push-in also hides a jump cut.
- Eye line is to the lens, with lots of hand gestures that fill the frame. The gestures are the "motion" in the live footage.

## Ending and CTA
- No spoken CTA, no end card, no logo. The last 3 s is the closing line "Mastering your psychology around money" as a type-on title. It ends on the thought. The result is a loop-friendly ending for Shorts (the title echoes the opening question).

## Steal for ZAB (techniques, applied to our footage)
1. **Two caption layers.** Put the topic and the "N days left" line as a pastel serif title at the top on a dark gradient plate. Put speech in a small pill caption at the lower third with grey-to-dark word highlight. Never let them share a zone. Our iPhone founder footage already has a free top third.
2. **Chapter cards for the beats we already have.** Day count, "FIRST SALES CALL", "THE NERVES SIDE", "WHAT WENT WRONG". A one-to-three-word spaced-caps card, then a one-line sub-title. Change card colour per chapter (coral, yellow, blue).
3. **Counting number card for the countdown.** "47 days left" rolls to "46" with motion blur and lands with a hand-drawn oval. The same card can count calls made, pitches sent, cash in. This is the cheapest "motion" we can add.
4. **Icon pair + drawn squiggle** for any "this leads to that" claim: "cold email" to "reply", "demo" to "no". Build it once as a HyperFrames component and reuse it as list bullets in the recap.
5. **Animated push-in to ~1.3x on the one human line**, hiding a jump cut, with all graphics flying out the top at the same moment. Hold the tight crop for 6-9 s with no graphics, then punch out and bring the title back. Use it on the nerves confession or on the "I got ghosted" line.
6. **Pace with graphics, not cuts.** One take, jump cuts only at a pose change, a new graphic or caption state every ~2 s. This suits our low-effort footage: we do not need B-roll to keep a 90 s Short moving.
7. (Bonus) Close on a type-on recap title that echoes the hook. No CTA slate.

## Artefacts
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/_HI_QPwLlGw.mp4`
- Cuts JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/_HI_QPwLlGw.cuts.json`
- Poster: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/_HI_QPwLlGw.jpg` (frame at 2.4 s)
- Preview: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/_HI_QPwLlGw.preview.mp4` (0-60 s: densest motion inserts, 540p)

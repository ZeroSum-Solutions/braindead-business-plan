# Noah Kagan: "Meet The Billionaire that Works a Normal Job" (retention-longform)

Study only. Local and private. Media stays in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=lBKfWcPT-Ug |
| Platform / form | YouTube, long form, 700 s (11:40), 16:9, 30 fps, pulled at 720p |
| Creator | Noah Kagan |
| Views | 9,510,242 (yt-dlp `.info.json`, pulled 2026-11-20) |
| Likes | 130,710 (1.37 % like rate) |
| Comments | 4,300 |
| Uploaded | 2023-11-25 |
| Outlier | 17.8x the creator median of 533,000 views (from the pick brief, not re-checked) |
| Guest | Larry Janesky, founder of Basement Systems (named on screen by a green lower-third) |

Transcript: none. YouTube returned HTTP 429 for the caption files on every attempt (yt-dlp and the watch script, `--no-whisper`), and Whisper is off the table. This breakdown uses burned-in captions read from frames. Quotes below are only what was legible in frames.

## Hook (0-3 s and on to about 10 s)

- Words: a mid-sentence interview line as a teaser, burned in as white lower-third captions: "What's the range of revenue ... a year?" ... "Over" ... "Yeah". A small **yellow "Coming up..." tag** sits top-left on every teaser frame.
- Visual: handheld walk-and-talk footage of the guest walking through a warehouse, then a hallway with a painted mural. Guest is in profile or walking away, the camera follows him. No title card, no intro, no logo. The question (revenue) is the hook; the answer is withheld.
- The first hard cut is at 2.77 s, then an 8.4 s hold, so the opening is slow and observational, not flashy. The tension comes from the withheld answer plus the "Coming up..." label, not from pace.

## Structure, beat by beat (timestamps from cuts and frames)

| Time | Beat | What you see |
|---|---|---|
| 0:00-0:10 | Teaser: the revenue question | Walk-and-talk, "Coming up..." yellow tag, white captions |
| 0:11-0:25 | Guest introduced with proof | Green name lower-third "LARRY JANESKY" with a white hand-drawn arrow, then a burst of his own TV-ad clips (vans, umbrella pitch, brand end card, conference stage). 14 cuts in 8 s. |
| 0:25-0:60 | Second teaser: "$650,000,000" | Guest at a sponsor wall, big green number overlay, "Coming up..." returns |
| 1:00-1:20 | Backstory | Archival photo of him at 17 building a roof frame; drone shot of a roof; "$18,000" green number overlay on a talking frame |
| 1:20-8:40 | Main walk-and-talk interview | Two-shot, host in a blue cap, guest in black polo, moving through the office. Burned-in white captions. Punctuated by B-roll: crawl-space inserts, thermal camera, a framed photo, a company mine-themed office |
| ~7:30 | Mid-roll CTA | Cutaway to Noah at his desk (yellow captions, taco neon sign): "It is only for people on my list" |
| 8:40-10:30 | Culture tour | The mine-themed office, "So we built all of this", "When someone says blue collar" in yellow |
| 10:30-11:35 | Closing exchange | Laughter, "A billionaire but ..." caption over a profile close-up |
| 11:35-11:40 | End card | Gold background, Noah smiling, arms crossed, "SUBSCRIBE FOR MORE BUSINESS TIPS", a dashed hand-drawn arrow loops to a small video tile |

## Cut data (HyperFrames `measure cuts`, file: `measure/lBKfWcPT-Ug.cuts.json`)

- 189 cuts, 190 shots over 699.6 s. Average shot 3.68 s, median 2.35 s, shortest 0.07 s (flash frames at 12.9-13.1 s), longest hold 29.1 s (593.1-622.2 s, the mine tour).
- Cuts per minute: 28, 16, 19, 15, 23, 25, 14, 14, 17, 8, 8, 2. The first minute is the busiest; pace falls off toward the end.
- Other long holds: 25.6 s (563.7 s), 21.1 s (532.3 s), 20.8 s (465.5 s), 18.2 s (681.4 s), 17.7 s (663.7 s), 15.0 s (109.2 s).
- Densest 60 s window starts at 10 s (30 cuts): the ad-clip burst.
- Pattern: a fast opener, then a steady 2-3 s rhythm that interleaves two-shots with cutaways, then long holds near the end once the viewer is committed. The median (2.35 s) is much shorter than the mean, so most of the video is quick cutaways with a few long holds.

## Captions

- Main caption: white, medium-bold sans, sentence case, lower third (about 8 % up from the bottom edge), centred, **phrase-by-phrase** (2-5 words per card), no background box, soft shadow. Words match speech, so it works with sound off.
- Teaser and "emphasis" captions: **yellow** version of the same style. Used for the teaser, the sponsor-wall teaser, and punch lines ("When someone says blue collar"), so yellow means "pay attention".
- Number overlays: big, bold, saturated **green** with a dark outline ("$650,000,000", "$18,000"), set near the speaker's chest, one number per beat.
- Name lower-third: green pill with white caps text, plus a white hand-drawn arrow pointing at the person.
- Noah's own cutaway uses yellow captions with a black bar, so his voice reads as a different "layer".

## Motion graphics

- Hand-drawn white arrows (curved, one stroke), label pills, big number pops, a small white-square-to-arrow marker. No kinetic type, no screen UI.
- Brand-style transitions only come from the guest's own TV ad (umbrella wipe), not from the editor.
- Dashed hand-drawn arrow on the end card, animated drawing on.

## Sound, music, silence

Read from structure only (no waveform analysis done): dialogue-led, light bed music under the teasers, quick cut-on-sound for the ad burst. No silence beat was observed in the frames. The laughter at the end is left in.

## Framing and camera

- Real handheld, walk-and-talk, 16:9, wide lenses, available light, shot at eye level. Camera moves with the subject, which hides jump cuts.
- Two-shots with a clear height difference and both people in profile make the exchange feel like eavesdropping.
- Cutaways are archival photos, drone, crawl-space, thermal camera and office B-roll, always matched to the sentence being said.
- Host appears in a second set (desk, taco neon) only for CTAs and reactions.

## Ending / CTA

- Mid-roll CTA at about 7:30 (join the email list), delivered by Noah on the desk set in yellow captions.
- End card: 5 s, gold background, "SUBSCRIBE FOR MORE BUSINESS TIPS", animated dashed arrow to the next video tile. No outro talk.

## Steal for ZAB (techniques, applied to our footage)

1. **"Coming up..." cold open.** Open on the single most surprising line from the call (the price, the "no"), burned in as captions, with a small yellow "Coming up..." tag, and hold back the answer. For ZAB: open on "what did you just say?" from a first sales call, then cut to "Day 61 of 90".
2. **Phrase captions in two colours.** White for speech, yellow for the line that is the joke or the stake. Same position, same size, so the colour carries emphasis, no extra graphics.
3. **One big number per beat.** A green dollar figure pops next to the speaker the moment it is spoken ("$0", "$49", "1 sale"). Our countdown ("N days left") can use the same pop style for the metric of the day.
4. **Name pill with a hand-drawn arrow** the first time a new person appears (a prospect, a customer), so cold viewers know who is talking in under a second.
5. **Front-load cuts, then hold.** First minute at roughly 28 cuts, then 2-3 s average, then allow one 20-30 s hold once the story is rolling. For ZAB: dense first 10 s from iPhone cutaways, then let a real phone call play out uncut.
6. **Cutaway to the host for the CTA only.** Keep the main frame on the action; the founder-to-camera reaction shot carries asks and jokes, in the same caption style but a different colour so it reads as a separate layer.

## Files

- Media (git-ignored): `media/lBKfWcPT-Ug.mp4`, `media/lBKfWcPT-Ug.info.json`
- Cuts: `measure/lBKfWcPT-Ug.cuts.json`
- Poster: `gallery/lBKfWcPT-Ug.jpg` (frame at 5 s: "Coming up..." plus the revenue question)
- Preview: `gallery/lBKfWcPT-Ug.preview.mp4` (first 60 s, 540p; the teaser plus the 28-cut ad burst)

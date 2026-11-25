# Startup Ignition - "When you finally launch your startup and the first customers try your product" (YouTube Short)

Study only. Local and private. Techniques are reusable; the footage, caption text and premise wording are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Media is in `../media/` (git-ignored). Poster and preview are in `../gallery/`.

## Source and real metadata (yt-dlp `info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=6zqJozie1mo |
| Channel | Startup Ignition (5,310 subscribers at pull time) |
| Uploaded | 2025-10-11 |
| Duration | 30.7 s (info.json says 31) |
| Views / likes / comments | 26,674,346 / 753,388 / 8,500 |
| Like rate | 2.82 % (753,388 / 26,674,346) |
| Channel median views (latest 30 Shorts) | 163.5, taken from the pick brief, not re-checked |
| outlier_x | 163,145.8 (26,674,346 / 163.5) |
| File | 608x1080 vertical, AV1 video, Opus stereo audio, 30 fps |
| Description | "Startup founder problems: 18 months of building the MVP and 18 seconds to break it." plus hashtags and a link-in-bio line |

Caution, same as the pick brief: the outlier ratio is not representative of this channel. A 5k-subscriber podcast account that normally gets about 160 views got 26 M on one clip, and the footage looks like found material (a stranger at a Sixt key-return box, not the channel's own people). Treat it as a premise and pacing study, not as proof that the account's method works.

Transcript: none. The subtitle fetch returned HTTP 429, Whisper is off, and the watch script's scene extraction failed (`ffmpeg: Unrecognized option 'vsync'`), so this breakdown is frames only. Sound content is not verified beyond level and silence data. Caption words are read from the burned-in text.

Tools: yt-dlp, HyperFrames `measure cuts` and `measure frames --range` (0-3 s and 8-16 s strips), ffmpeg contact sheet at 1 fps and a 22-30.7 s strip, ffmpeg `silencedetect` and `volumedetect`. Saved cut data: `../measure/6zqJozie1mo.cuts.json`.

## What it is
One unbroken handheld phone shot of a stranger trying to return a rental-car key at an orange Sixt "Key Return" box in a parking structure. He fumbles with the slot and drawer, the box's lower panel flops open, then the panel comes off and lands on the ground. A single black-pill caption supplies the entire joke by relabelling it as a startup launch. No edit, no music cue, no on-screen effects. The edit IS the caption.

## Cut data (HyperFrames `measure cuts`)
| Metric | Value |
|---|---|
| Cuts | 0 (`cuts: []`, `not_cuts: []`) |
| Shots | 1 (0.00-30.73 s) |
| Average / median / longest hold | 30.73 s / 30.73 s / 30.73 s |
| Camera motion | handheld drift all the way through; a fast whip-pan and re-frame at about 24-28 s to follow the falling panel (no cut, the shot stays continuous) |
| ffmpeg scene score >0.15 | no frames flagged, agrees with the tool |

## Hook (0-3 s)
- Words: "When you finally launch and the first customers try to figure out your product" (burned in from frame 0, visible for the entire video).
- Visual: man in a black puffer jacket stands at the box and dangles the key fob a hand's length above the slot, grinning. Bright orange box against a dark parking-structure wall gives a single strong colour anchor. At 2.4-3.0 s he lowers his hand to drop the key.
- Why it works: the caption states the premise in one line before anything happens, so the viewer reads "founder launch" and then watches a tiny, doomed interaction with it. Frame 0 already contains the whole setup (caption, object, person, imminent action), so there is no warm-up.

## Structure beat by beat (times estimated from the 1 fps sheet and the strips, +/- 1 s)
| Time | Beat | Visual |
|---|---|---|
| 0-3 | Setup, caption reads as launch day | man holds key over the slot, smiling |
| 3-8 | First attempt, small confusion | he bends in, hand on the slot lid, looks for where it goes |
| 8-14 | Fumbling with the drawer | pulls a small drawer out, tries the key in it, pushes it shut, repeats (about 5 s of the same action) |
| 14-16 | First break | the lower flap on the box pops open |
| 16-24 | Escalation | he leans into the opening, reaches inside with the key; a white receipt flutters on the luggage in the foreground |
| 24-28 | Payoff | the flap comes fully off, flies out and lands on the ground; the camera whips to follow it |
| 28-30.7 | Aftermath | camera re-frames on the broken box, he stands up holding the key |

Pacing: it is a slow burn, about 14 s of repeated small failure, then one 4 s escalation. There is no punchline text; the object breaking is the punchline.

## Caption style
- Single static caption for all 30.7 s. It never animates, swaps or highlights.
- Weight: heavy, rounded-condensed sans, bold. White text, a 3-line stack, centred in its own box.
- Case: sentence case, no capitals for emphasis, no emoji.
- Colour: white on a solid black rounded rectangle (pill with large corner radius), about 80 % of the way to full opacity-black.
- Position: upper third of the frame, about 8-17 % from the top, and horizontally near centre of the left half. It sits across the Sixt sign and does not cover the action (the box and hands are in the lower two thirds).
- Phrase, not word-by-word. No emphasis colour, no italics.

## Motion graphics
None. No zooms, shake, arrows, stickers or reaction faces added in the edit. All movement is the real handheld camera.

## Sound
- Mean level -25.9 dB, peak -1.0 dB, stereo Opus. Sound is present throughout (likely ambient and the actual clatter), but no transcript, so what is audible is unverified.
- Two short silences (below -35 dB): 28.26-28.65 s and 29.29-29.74 s, right after the panel falls. A natural drop after the impact, it reads as a beat of "did that just happen".
- No music evidence from the data. The impact sound is the sound design.

## Framing and camera
- 9:16, phone held roughly waist-to-chest height, subject at medium-wide, box in the right third and the man at left. The box is the visual anchor and is a saturated orange against a muted grey-brown set.
- Foreground clutter (luggage with a Gucci-style print, a white receipt) gives depth and a sense of a real, unplanned moment.
- The camera is never locked off: its drift sells "someone's filming this".

## Ending / CTA
No CTA, no end card, no loop trick. It ends on the aftermath at 30.7 s. The description holds a link-in-bio line and a "follow and subscribe" line, but nothing in the video asks for it. Watch time probably comes from the short length, the slow escalating failure and a strong sense of "wait for it".

## Steal for ZAB (technique, applied to our footage)
1. **Premise-in-caption on frame 0.** Put the whole joke in one caption line before any action: a first-call or launch-day relabel, e.g. a real shot of Devin refreshing the Stripe dashboard with a line like "When the agent says it shipped and you check the product". Keep the same pill: bold sans, white on black, upper third, never animated.
2. **Let one unedited take run when the real moment is the joke.** If a founder fumble, an agent breaking something on screen, or a nervous pre-call pace is filmed in one go, ship it as one shot instead of cutting to "improve" it. Zero cuts is a valid choice when the escalation is physical.
3. **Escalation shape: 40 % calm, 45 % repeated small failure, 15 % break.** For "N days left" clips, hold the setup until the first obvious problem, then repeat the same failed action 3-4 times before the bigger failure. Time the escalation to land after the half-way mark.
4. **Use real handheld camera as the only motion.** No zooms or shake added in post. Whip-pan to the thing that broke (the dashboard error, the empty chair, the phone that does not ring), then re-frame back to the person.
5. **Silence beat after the payoff.** Cut or duck the sound for 0.4 s right after the break, twice if it fits, instead of adding a sting. This is a cheap, free "reaction" beat we can do in the edit.
6. **Keep the caption out of the action zone.** Reserve the top third for the pill and film so the key object sits in the lower two thirds. Plan the framing for it when shooting on the iPhone.

Do not copy: the Sixt box, the man, the exact caption wording, or the founder-launch premise as a shot-for-shot remake.

## Verdict for Devin
Worth studying as a one-take comedy pacing and "caption is the joke" reference, not as a growth model. A single-premise relabel plus a physical failure carried 26.7 M views at a 2.82 % like rate, but the account has no repeatable system behind it (median about 160 views), so do not expect the technique to reproduce the reach without an equally strong visual moment.

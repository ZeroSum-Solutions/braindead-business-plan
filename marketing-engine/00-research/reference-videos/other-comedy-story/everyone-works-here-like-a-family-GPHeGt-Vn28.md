# Reference breakdown: Dropout, "Everyone Who Works Here Is Like a Family" (YouTube Short)

Local, private, study only. Do not republish, re-upload or send the video. Copy the techniques, never the content.

## Source and real metadata (yt-dlp `info.json`, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=GPHeGt-Vn28
- Channel: Dropout. Title: `"Everyone Who Works Here Is Like a Family" 😖`
- Views 525,301 | likes 10,073 | comments 116 | uploaded 2026-08-30 | duration 13 s
- Format: 608x1080 (9:16), 24 fps (23.976), AV1 video + Opus stereo. Bucket: other-comedy-story.
- Tags: comedy, humor, funny, dropout, improv comedy. Description: one promo line for the show "Ultramechatron Team Go!" plus hashtags `#shorts #brennanleemulligan #ultramechatronteamgo`, then the usual Dropout.tv subscription block.
- Relative performance: the picker's note says about 4.9x the channel median (107,000 views). That median is from the picker, not from this pull.
- Local file: `media/GPHeGt-Vn28.mp4` (git-ignored).
- Transcript: YouTube returned HTTP 429 on caption download (4 tries over ~1 min), `--no-whisper`. Words below are **read off the burned-in captions** (frame sweep plus caption-region change detection), which is reliable for this clip because every word is captioned. Exact speaker of the last two words is inferred (see beat 5).

## Method
- ffmpeg scene detect `select='gt(scene,0.3)'`: 2 cuts (8.217 s, 12.429 s), so **3 shots**. Threshold 0.15 gives the same two cuts, so there are no soft cuts or hidden jump cuts.
- Caption-region change detection (crop of the caption band, scene > 0.04) gave the caption-change times below.
- `silencedetect` and per-0.5 s `volumedetect` for sound. 14 key frames sampled, 8 kept in `../frames/other-comedy-story-GPHeGt-Vn28/` (480 px JPEGs, all under 200 KB).

## Hook, first 3 s
- Words (caption by caption): 0.33 "Y'know" / ~0.5 "this is not a bad place to work" / **1.6-2.27 nothing, a dead-air beat** / 2.25 "We got a lot of great people" (out here).
- Visual: a man in a light-blue short-sleeve shirt and a rubber-duck tie leans over a cubicle wall, low angle, giving an earnest "culture" speech. Foreground, out of focus and facing away: the back of a listener's head, silver headband, purple metallic cape. The costume against an office is the whole visual premise and it reads with no sound.
- The Short enters **mid-speech**: audio is already at speech level at 0.03 s, the first caption lands at 0.33 s. No logo, no title card, no setup line. The video title (with the grimace emoji) does the framing, so the first frame can be pure scene.
- The 0.67 s of silence at 1.6-2.27 s is inside the hook. Audio drops from about -25 dB to -48 dB (true near-silence), the caption goes blank, the boss's smile holds. That is the first laugh beat: the boss says "not a bad place to work", pauses, and the pause is the joke.
- Frames: `f1-0s.jpg`, `f2-2s-pause.jpg`, `f3-3s.jpg`.

## Structure, beat by beat
| Time | Beat | What is on screen | Caption event |
|---|---|---|---|
| 0.00-0.33 | Cold open | Boss mid-gesture, listener's head blurred below | none yet |
| 0.33-1.6 | Opener | Boss leans in, "casual" tone | "Y'know" then "this is not a bad place to work" |
| 1.6-2.25 | Awkward pause | Boss holds a smile, silence | caption off, audio -48 dB |
| 2.25-3.8 | Boast | Boss points, nods | "We got a lot of great people" / "out here" (3.21) |
| 3.8-5.8 | Stumble | Boss hunts for the word, both hands up | "It, it's..." (3.8) / "It honestly," (4.38) / "it feels like a family" (5.05) |
| 5.8-8.2 | Ask | Hands open, eyes up, leaning forward | "and I want you to feel like" (5.76) / "you're part of that family" (7.26) |
| **8.217** | **Hard cut: reaction** | Reverse shot to the cape character, face-on, blue face paint, silver band, deadpan | "Yeeesssss" (8.22 to about 9.05) |
| ~9.05-11.9 | Mock echo | Same locked shot, he says the line back, flat | "We all work in the same office," |
| 11.89-12.43 | Landing | Same shot | "like a family" |
| **12.429** | **Hard cut: button** | Back to the boss, which hits the last 0.57 s of the clip. "like a family" caption stays up across the cut | "like a family" (carried over) |
| 12.43-13.0 | End | Boss held, smile, clip stops | none |

Beat 5 note: the drawn-out "Yeeesss" is the cape character's reply. The caption "We all work in the same office, like a family" is most likely the cape character repeating the boss's line back with a flat tone. We could not verify the speaker without audio, so treat it as a likely read.

## Shot count and rhythm
- **3 shots in 13 s**: 8.22 s, 4.21 s, 0.57 s. Average 4.3 s per shot (13 / 3).
- Cuts: 2, both hard cuts, no transitions, no zooms, no whip, no flash frames. The cut count is 0.15 per second, the opposite of typical Shorts pacing.
- The energy comes from the **caption rhythm and the speech**, not from the edit. About 11 caption changes in 13 s (one every 1.1 s on average, range about 0.5 to 1.5 s). About 47 spoken words, so about 3.6 words/s overall and about 4.5 words/s in the boss's run.
- The rhythm is long shot, long-ish shot, tiny shot. The very short last shot is a button, not a new scene.

## Caption style (burned in, one block, two layouts)
- Font: heavy geometric sans-serif (reads as Proxima/Circular-style bold) in **sentence case** with the original punctuation kept ("Y'know", "It, it's...", "Yeeesssss" with stretched letters to mirror the sound).
- Colour: solid white with a thin dark outline and a soft shadow. No colour highlighting, no emoji, no active-word colour.
- Delivery: **phrase by phrase**, 1 to 6 words, max 2 lines, centred. Not word by word. Chunks follow the speech's breath groups, so the pause at 1.6 s shows as an empty screen.
- Position, shot 1: at the **seam** of a stacked layout (see framing), caption text straddles the black bar at roughly 48-55 % of frame height (y about 520-610 of 1080). Position, shot 2: lower third, y about 700-770.
- Size: cap height about 40-45 px in a 608 px wide frame, so each line spans roughly 55-85 % of the width. It is big enough to read at thumbnail size.
- Emphasis comes from **timing and spelling**, not styling: blank captions for silence, stretched letters for the drawl, the same text held across a cut.

## Motion graphics
- None. No kinetic type, no animated caption pop, no sound-effect text, no lower third, no zoom punch, no stickers, no emoji overlays. The only graphic element is the caption.
- Design lesson: with a funny enough performance and a tight caption, graphics are not needed.

## Sound
- No music bed. The audio drops to near-silence (-48 dB) for about 0.67 s at 1.6-2.27 s, which proves there is no continuous music or room-tone bed under the clip. A bed would not fall that low.
- Dialogue-only mix, steady level (about -22 to -28 dB mean per 0.5 s). A short tail dip at 12.5 s (about -38 dB) as the clip ends.
- No sound effects, no stingers, no riser. The silence is the sound design.

## Framing and camera
- Source is clearly widescreen scripted TV, reframed to 9:16 by the channel (not shot vertical).
- **Shot 1 is a stacked two-crop**: the boss on top, a re-cropped blurred over-the-shoulder foreground (the listener's head and cape) below, split by a thin black bar. Our read: two crops of the same scene fill the tall frame, and the caption sits on the seam. The listener's blurred head gives a built-in "who is hearing this" without cutting away.
- **Shot 2 is a single widescreen crop with black bars** (top and bottom about 48 px, measured with cropdetect). Face-on, eye-level, shallow depth of field, the cape character centred, the dressed office behind.
- Camera is locked off in both shots. No handheld, no push-in. Movement is all the actor's: gestures, eye line, the lean.
- Colour: desaturated teal-grey office, one saturated accent per shot (yellow duck tie, purple cape plus blue face paint). Easy to read in a feed.

## Ending / CTA
- No on-screen CTA, no end card, no logo. The clip ends on the boss's face 0.57 s after the cut and just stops (no fade). The call to action lives in the description and pinned context: "Have you watched Ultramechatron Team Go! on Dropout yet? 🤔" plus the Dropout.tv link. In-video it is the joke only.
- Loop shape: it ends on the same character it opens with, so a replay re-enters on the same face.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. **Enter mid-sentence, no intro.** Start the audio at full speech level at 0 s and use a caption within 0.4 s. For the countdown: open on "Day 12. We are 11 days out and..." already in progress, with the title doing the setup job. Bot rule: no logo bumper, no "hey guys" ever.
2. **Use the dead-air beat as a joke.** One 0.5-0.7 s drop to true silence plus a blank caption after a founder line that is too confident ("this is going fine"). Cut the room tone as well as the word, so it feels like silence, not a gap. This is the cheapest laugh we can make with phone footage.
3. **Two to three shots, not twenty.** Put the long take on a single locked phone frame and spend the cuts on one reaction. For ZAB: hold the founder talking to camera 6-8 s, hard cut to the thing he is nervous about (the metrics screen, the empty inbox, the cat) for the last 4 s, then a 0.5 s button back to his face. Motion Designer: do not add zooms to cover a flat take.
4. **Carry the caption across the cut.** The last words ("like a family") stay on screen through the cut so the punchline lands in two shots. Editor: render caption tracks on a layer above the cuts, not per clip, so a phrase can span a cut.
5. **Phrase captions in sentence case, with stretched spelling for drawls.** Heavy sans, white, thin outline, 1-6 words, max 2 lines, centred at the seam or lower third, no highlight colours. Type "Yeeesssss", "It, it's..." and "um..." as spoken, since the stumble is the comedy of nerves. Make blank captions for silences.
6. **Fix the 9:16 stack for wide phone shots.** If we shoot landscape or have a screen recording, stack two crops (face above, the thing he is looking at below) with a thin black seam and put the caption on the seam. It is a free 9:16 layout, and the seam gives the captions a fixed anchor.

## Caveats
- A 13-second clip cut from a scripted show with a trained cast. The comedy rests on performance, so the structure transfers and the production value does not.
- We could not hear the audio, so the "no music" call rests on the -48 dB measurement and the speaker call in beat 5 is an inference.
- The 4.9x median multiple and the 107,000 median come from the picker, not from this pull.

# Gibberlink: two AI agents on a phone call (EtNagNezo8w)

Study only. Local file at `media/EtNagNezo8w.mp4` (git-ignored). Do not republish. We reuse the technique, not the content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=EtNagNezo8w |
| Title | Two AI agents on a phone call realize they're both AI and switch to a superior audio signal ggwave |
| Channel | Anton Pidkuiko (19,600 subscribers) |
| Uploaded | 2025-02-23 |
| Views | 14,230,494 |
| Likes | 291,946 (about 2.05% of views) |
| Comments | 18,000 |
| Duration | 69.6 s, 1920x1080, 30 fps (landscape, not vertical) |
| Captions on YouTube | none (no manual or auto subs), so frames plus audio-silence analysis only; no Whisper run |
| Chapters | none |
| Bucket | field-ai-demo |

Context from the description: project won the ElevenLabs London hackathon (2025). Description opens with "Try Gibberlink mode here!" plus a link and "(open on two devices)". That is the CTA, and it lives in the description, not in the video.

## Measured facts

- Scene detection (`select='gt(scene,X)'`): 0 cuts at 0.30, 0 at 0.15, 0 at 0.03. The video is one locked-off take. Shot count = 1. Average shot length = 69.6 s.
- Last frames fade to black over about 1.5 s (visible in the 60-70 s strip). No end card.
- Audio: integrated loudness -24.4 LUFS, loudness range 19.2 LU (wide, quiet source with spikes). Silence detect (-40 dB, 0.4 s min) found hard-silent gaps at 3.2-5.8 s, 13.1-15.2 s, 25.4-27.1 s, then roughly 1 s gaps every 3-6 s from 29 s to 57 s. No continuous bed fills the gaps, so there is no music track. I did not listen to the audio; this is inferred from the silence data.

## Hook, first 3 s

- Visual at 0 s: a laptop (left) and a phone (right) on a wood table, grey wall, shallow depth of field. Laptop shows a soft blue orb, phone a dim red orb, both labelled "Connecting".
- 0.5 s: both orbs light up. Blue = agent 1 (hotel), red = agent 2 (caller).
- Words: a caption streams in at bottom left, "Thanks for calling Leonardo Hotel. How can I help you today?" (typed out live, finished by about 3 s). Speaker marker is a blue dot emoji.
- The hook is not a claim or a title card. It is a mundane phone call, so the viewer's brain files it as normal, which makes the twist land harder. There is no on-screen title text at all.

## Structure, beat by beat (time from 4 s, 1.5 s and 2 s frame sheets plus silence data, accurate to about 1 s)

| Time | Beat |
|---|---|
| 0-3 | Setup. Blue agent answers the hotel line. Captions stream word by word. |
| 3-6 | Silence (2.6 s). Red agent has not replied yet. Held on the static shot. |
| 6-13 | Red agent: "Hi t... He's look... Is your hotel available for weddings?" (caption shows the speech-to-text stumbling, "Hi t", "He's look", then the clean sentence). |
| 13-15 | Silence (2.1 s). Beat before the turn. |
| 15-19 | The twist, said plainly by blue: "Oh, hello there! I'm actually an AI assistant too." Then "What a pleasant surprise..." |
| 19-25 | Blue offers the switch: "Before we continue, would you like to switch to GibberLink mode for more efficient communication?" |
| 25-27 | Silence (1.7 s) and the red orb disappears from the phone. This is the pivot. |
| 27-69 | New mode. Speech stops. Audio becomes data-over-sound beeps. The captions stop. Short text lines appear on the laptop screen and phone screen instead ("is it better now?", "Yes! Much faster! Guest count?", "About 150 guests. Any availability?", "Pricing varies! Need the email for details?", "Catering? Decoration? Room blocks? What's needed?", "Great! Options vary! More info needed! Phone number?"). A small blue or red bar icon shows who is sending. Each exchange is about 3-6 s with a short silence between. |
| 66-70 | Slow fade to black on the last exchange. No logo, no end card. |

The story has two acts only: normal talk (0-25 s) then "machine mode" (27-70 s). The one story beat (they realize they are both AI and switch) is the whole video.

## Shot count and rhythm

- 1 shot, 0 cuts, 69.6 s. Rhythm is carried by dialogue turns and silences, not by edits. Turn length is 3-7 s with 1-2.6 s silences. The silences are the pacing device.

## Caption style

- Two caption systems, and the change between them is the edit:
  - Act 1 (0-25 s): burned-in live-transcript captions. Position: bottom left, over the table in the lower third of the frame. Font: plain grotesque sans (Arial/Helvetica look), regular weight, sentence case, white, no box, thin dark shadow only. Reveal: streams in as the speaker talks (partial words like "Thanks for c", "Is your hotel available for w" are visible), so it reads as a real-time transcript, not a polished subtitle. Speaker ID: a coloured dot emoji at the start (blue = hotel agent, red = caller). No bold or colour emphasis on words.
  - Act 2 (27-69 s): no overlay captions. The text lives inside the devices, in a monospace terminal-style font with emoji, 1-2 short lines per device screen, centred. This is the screen content, not an editor overlay.
- No emphasis styling, no word highlight, no zooms on the text.

## Motion graphics

- None added in edit. All motion is on-device UI: a pulsing orb (blue laptop, red phone), a small progress or sound-bar icon that appears when sending data. The orb colours double as the character colours and match the caption dots. Total designed-in colour system: two colours.

## Sound, music, silence

- No music. Real room capture of two speakers, voices from two text-to-speech agents, then a data-tone burst in act 2. Silence is used 6 or more times as punctuation, including the longest on the pivot. The sound change at about 27 s (voice to beeps) is the audio hook for the second act.
- Because the loud-to-quiet range is wide (LRA 19.2), the tones are likely quiet. Loudness on our versions should be checked for phone speakers.

## Framing and camera

- Locked-off tripod shot, eye level slightly above the table, about 25 degrees down on both devices. Both screens in frame at once, so the viewer sees both sides of the conversation without cutting. Warm wood table, cool grey wall, dark screens: two big dark rectangles that make the coloured orbs pop. Light is soft and even. No handheld, no zoom, no punch-ins.
- Real hardware, real tabletop, no screen recording. It reads as proof.

## Ending and CTA

- Fade to black on an unresolved exchange (they are still talking). No spoken or written CTA in the video. The CTA is the first line of the description ("Try Gibberlink mode here!" with a link, "open on two devices"). The viewer's comments (18,000) and shares did the rest.

## Steal for ZAB (daily founder countdown series, real phone footage, comedy of nerves)

1. **One locked take, two-act structure.** Film each daily episode as one propped-phone take (or at most 2-3 cuts), with a hard "mode switch" at the 40% mark (act 1 normal, act 2 the nerves or the twist). Gibberlink needs zero edits because the story has one turn. Our Video Editor bot should default to "cut less" and only cut when the story beat changes.
2. **Live-transcript captions in the lower third, left aligned, speaker dot, streamed in.** Burn in white regular-weight sans captions that type out as the founder speaks, with a coloured dot per speaker (founder vs. the bot or a phone voice). Keeps the "this really happened, unedited" feeling. For comedy of nerves, leave the stumbles in the text ("Hi t... He's look...") and let the caption stumble with the speaker.
3. **Open mid-normal, not with a title card.** Hook is a believable, boring first line with the live caption, then the turn comes about 15 s in. For a countdown series, the day number can live on the device screen (a prop) rather than a graphic overlay.
4. **Silence as a cut.** Leave 1.5-2.5 s of dead air before the turn and on the pivot. For nerves comedy, hold on the founder's face or the phone during the pause. Motion Designer bot: do not add whoosh or music under these.
5. **Two-colour character system.** One colour dot and orb per speaker, repeated in captions and on-device UI. For ZAB use our brand accent for the founder and one neutral for the other side, so a viewer can follow speakers with sound off.
6. **Put the CTA in the description and on-device, not in a closing card.** End on a fade to black mid-action, with the link and "try it" as the first description line. Gibberlink got its views from a 70 s clip, not a slick ending. Our ZAB episodes can fade out on the countdown number or the unresolved moment.

Caveats: this video is an outlier (14.2M views vs a 1.04M channel median on only 4 uploads), driven by a viral story idea (two AIs talking) more than edit craft. Treat the edit choices above as "do not get in the way of the idea", not as a proven edit formula. Landscape 16:9 here; ZAB footage will be vertical, so the two-device-in-frame trick maps to a founder plus a phone prop in one vertical frame.

## Key frames (tracked, under 200 KB each)

`../frames/field-ai-demo-EtNagNezo8w/`: `00s.jpg`, `03s.jpg` (hook), `13s.jpg`, `17s.jpg` (twist), `24s.jpg` (switch offer), `28s.jpg` and `40s.jpg` (machine mode), `69s-end.jpg` (fade).

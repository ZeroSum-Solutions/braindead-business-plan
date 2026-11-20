# Tom Scott: "After ten years, it's time to stop weekly videos." (retention-longform)

Study only. Local and private. Media stays in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=7DKv5H5Frt0 |
| Platform / form | YouTube, long form, 490 s (8:10), 16:9 (montage part letterboxed), 25 fps, pulled at 720p (AV1 source) |
| Creator | Tom Scott |
| Views | 12,183,920 (yt-dlp `.info.json`, pulled 2026-11-20) |
| Likes | 1,062,425 (8.72 % like rate) |
| Comments | 57,000 |
| Uploaded | 2024-01-01 (ten years to the day after his first weekly video) |
| Outlier | 9.4x the creator median of 1,300,000 views (from the pick brief, not re-checked) |
| Production | Not a solo shoot. Credits list a producer, director, DoP/editor/colourist, stunt coordinators, drone team, pilot, composer and a sound mixer. Treat it as a crewed short film, not a phone video. |

Transcript: none. YouTube returned HTTP 429 for the caption files on every attempt (yt-dlp, a direct fetch of the timedtext URL, and the watch script with `--no-whisper`), and Whisper is off the table. The video has no burned-in captions. So there are no quotes below. The words are described from the title, the description text and what the frames show. Audio levels were measured only for the first ~310 s (the WAV pass was cut short).

## Hook (0-3 s and on to about 10 s)

- Words: not captured (see above). The title and description say the point: after a decade he is stopping the weekly series. The title is the hook; the video then opens straight into talk with no title card, logo or music sting.
- Visual: one medium-wide frame, Tom in a grey hoodie with a lav mic clipped to it, standing in a yellow-grass field with a solar farm behind him. Hands move all the time. By 5 s both arms are wide open. Light is soft overcast, daylight, nothing staged to look "designed".
- Pace: no cut in the first 289.7 s. The hook is a person already mid-thought, not a teaser montage.

## Structure beat by beat

Cut data is from `measure cuts` (frame-accurate). Beat labels are from frames; where I could not hear the words I say so.

| Time | What the frames show | Role |
|---|---|---|
| 0:00-0:10 | Tom in the field, gesturing, camera slightly low and wide | Cold open: the confession starts, no preamble |
| 0:10-4:30 | One continuous take. The camera drifts and walks with him, background moves from grass and brambles to a concrete airstrip. He changes stance, points, turns, walks. | The essay. Movement across the location does the job cuts normally do |
| ~4:30-4:49 | He reaches the concrete runway, looks toward a helicopter, turns and starts to run | Setup for the visual payoff |
| 4:49.7 | First cut of the whole video (jump from the run into a helicopter shot) | The only "break" until the end. It lands after almost five quiet minutes, so it feels huge |
| 4:49-7:35 | Fast montage, about 1 cut per second: helicopter, harness clip, cockpit, archive clips of his old videos (pool jump, rollercoaster, flying biplane, big white balloon, cave climb), him hanging under a helicopter | The "what I got to do" reel. Old phone footage and new cinema footage are mixed |
| 7:14.7-7:26.6 | An 11.9 s hold: drone shot of him dangling in a wide sunset sky | The emotional peak. The one long shot inside the montage |
| 7:36-8:10 | A 34.0 s hold (longest after the take): helicopter and a tiny figure under it against a sunset, ends on black at about 8:07 | The ending. Visual and audio silence do the closing line, no CTA |

## Cut data (`measure cuts`, JSON saved)

Saved at `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/7DKv5H5Frt0.cuts.json`.

- 98 cuts, 99 shots across 490.3 s.
- Cuts start at 289.72 s. Everything before it is one shot, 289.7 s long. That is the longest hold in the video and 59 % of the runtime.
- Whole video: average shot 4.95 s (misleading), median 1.04 s.
- After the first cut: 98 shots, average 2.05 s, median 1.04 s. 53 of the 99 shots are 1.1 s or shorter, the shortest 0.16 s.
- Other holds: 34.0 s final shot, 11.9 s drone shot, rest under about 4 s.
- Cuts per 30 s from 270 s: 8, 17, 13, 16, 18, 10, 16. So the montage runs steadily at about one cut every two seconds, no ramp.
- Shape of the cut curve: zero, then a wall of cuts, then two long holds. That contrast is the retention device.

## Captions

None. No burned-in captions, no word-by-word type, no lower-thirds. The only on-screen graphic I saw is a small telemetry overlay ("g 3.7, jerk -0.2 g/s") on one archive cockpit clip. Retention came from the person and the take, not from type.

## Motion graphics

Almost none. No animated titles. Letterbox bars appear on the cinema montage shots (2.39-style), while the archive phone clips fill the frame, which marks "new vs old" without any label.

## Sound, music, silence

- First 4:50: dialogue only, steady at about -16 to -19 dBFS RMS (20 s windows), no music bed I could detect from levels or by ear on the frame timeline. Natural room tone.
- From about 4:49 the average level drops to about -21 to -23 dBFS: music (credits name a composer, "Lifted") takes over under a montage.
- Ending: long hold on the sunset, then black at the end. I did not measure the last 3 minutes of audio, so I cannot state the exact fade length.

## Framing and camera

- 0-4:50: medium-wide, subject slightly left of centre, eye-level to slightly low, the camera floats with him (gimbal or steadicam feel), locked on his upper body and the landscape behind him.
- Plenty of head-room and depth. He walks from foreground to a runway, so the location tells part of the story.
- Montage: cinema lenses, drone, dolly, close inserts (carabiner, dials, boots), plus found phone footage.

## Ending and CTA

No CTA on screen that I could see. It ends on a long wide of him rising under a helicopter into a sunset, then black. The links (podcast, newsletter) sit only in the description. Closing on an image, not a plea, is the point.

## Why it works (one line)

An uncut four-minute personal take earns the audience's trust, then one hard cut and a dense reel pay it off, and a long silent hold at the end lets the feeling land.

## Steal for ZAB (techniques, not content)

1. **Open on a day number, not a title card.** Start straight on the founder mid-thought on the "N days left" line, no logo, no intro. Same move as Tom opening mid-sentence: the premise is the hook.
2. **One long walk-and-talk take for the confession.** Shoot the nervous truth as a single phone take while walking from one real location to another (desk to street, car to the building before a sales call). Movement changes the background and replaces cuts. Do not cut in the middle; only trim the ends.
3. **Save the first cut for the payoff.** Keep zero cuts until the real "moment" (the call connects, the Stripe notification, the door opens), then cut hard. A cut after minutes of stillness feels like an event.
4. **Reel of old clips as a callback.** After the confession, a 1 cut/second montage of our own earlier "N days left" clips (day 1 nerves, first call) mixed with the new footage, new in clean framing, old in raw phone frame, to show time passing.
5. **End on a long silent hold.** Close with 10-30 s on one wide image (founder alone, empty desk, sunset out the window), room tone only or one quiet music bed, then black. No "subscribe" line in the last shot; put it in the description or pinned comment.
6. **Sound is the pacing.** Dialogue at a steady level, music only for the montage, so the drop into music is the cue to the viewer that the mood has changed. Apply the same two-state mix to the daily video.

Cost caveat: the polish here is crewed and expensive; copy the structure (no-cut confession, one cut, reel, silent hold), not the helicopter.

# MAUSBOT-JOB-01 · Day 1 ranges, assemble, script

**Marketing Chief:**

@Story Miner Story Miner: Job MAUSBOT-JOB-01, steps 1 and 2 (assemble + script) for the Day 1 founder video from real phone footage. Working folder: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine (all paths relative to it).

Inputs:
- Footage index: 07-outputs/phone-edits/footage-index.json. Use the edit-B segment list (alias edit-B-v1; v2/v3 have the same segments). Source clips: IMG_0311, IMG_0285, IMG_0286, IMG_0310, IMG_0309.
- Rights/consent: 07-outputs/phone-edits/rights.json. Intake spec: 07-outputs/phone-edits/intake-spec.json.
- Story notes: 00-research/reference-videos/PLAYBOOK.md section 3B ("56 days left") and section 2 (R1, R5, R6, R13).

Step 1, assemble:
  bin/engine cut assemble --day 1 --lane real-footage --clips IMG_0311,IMG_0285,IMG_0286,IMG_0310,IMG_0309 --range <STEM=start-end> ... --transcript
Start from the edit-B segments as --range values (check with `bin/engine cut assemble --help` whether a stem can take several --range flags; if not, pick the one span per stem that best keeps the story and still leaves out the forbidden content). It converts HDR to SDR locally, keeps recorded order, and writes assets/raw/real-footage/day-01/transcript.txt.

Content limits (you check them against transcript.txt, word by word):
- Leave out the "50K per month" / "earns at least like 50K per month" money claim (IMG_0285), "1,500 cards", "19 years", and every identifying detail of the lead (IMG_0308, IMG_0309, IMG_0310: business type/name such as the greeting card company, numbers, years). If any of it is in transcript.txt, change the --range values and re-run assemble until it is gone.
- Meagan and Alex (IMG_0285, IMG_0286) have consent pending: their parts may stay in for review; just list which ranges they appear in.

Step 2, script: write a script-v1 file whose lines are verbatim words from transcript.txt (no invented words, no reworded lines; trimming and reordering by line is fine only if it does not change meaning). Hook 7 words or fewer (PLAYBOOK 3B wants the verdict line first if it is in the footage, e.g. the real reaction after the call). Ending: {type: question, line: <a question line that is in the transcript>}; if no spoken question exists, tell me and propose the closest verbatim line rather than inventing one. Match the shape of assets/raw/day-01/script.json. Save it as assets/raw/real-footage/day-01/script-v1.json (or the lane folder assemble used) and load it with:
  bin/engine cut script <file> --day 1 --lane real-footage

Hard rules: lane real-footage only; never touch 07-outputs/acceptance-01; nothing leaves this Mac; no Higgsfield, no paid/billed model calls, no Slack, no posting or contacting anyone; do not run `bin/engine judge asset`; no git push/reset/stash.

Report back: each command with its exit code, the final --range list, the output folder, the path of transcript.txt and the script file, the hook line, the ending line, a line-by-line confirmation that every forbidden phrase is absent from the transcript, and which ranges contain Meagan or Alex.

**Story Miner:**

Starting with the footage index and the assemble help.

> Bash

> Bash

> Bash

> Bash

> Bash

> Bash

**Story Miner:**

Assemble fails on IMG_0309 during the HDR-to-SDR conversion. I'm checking why.

> Bash

> Bash

> Bash

**Story Miner:**

Remuxing to video plus the first audio track lets the conversion succeed. I'll put the result in the engine's SDR cache so assemble reuses it.

> Bash

> Bash

> Bash

> Bash

**Story Miner:**

Assemble now gets through the conversion. The transcript step then fails because the lane's `v1` work folder doesn't exist. I'll create the folder and re-run.

> Bash

> Bash

> Bash

**Story Miner:**

The forbidden words sit at output 37.4–48.2 s, which is the two IMG_0310 spans. I'll drop IMG_0310 and re-run.

> Bash

**Story Miner:**

The transcript is clean: none of the forbidden phrases appear. Next I'll check how `cut script` validates the ending and hook.

> Bash

> Bash

**Story Miner:**

Writing the script now and loading it.

> Bash

**Story Miner:**

**Steps 1 and 2 of MAUSBOT-JOB-01 are done.** `transcript.txt` has none of the forbidden content, and the script loads with exit 0.

**Commands and exit codes**
| Command | Exit |
|---|---|
| `bin/engine cut assemble --day 1 --lane real-footage --clips IMG_0311,IMG_0285,IMG_0286,IMG_0310,IMG_0309 …` (your spec, all 13 edit-B ranges) | failed |
| Same, after two fixes (below): first run with IMG_0310 included | 0, but the transcript had forbidden content |
| `bin/engine cut assemble --day 1 --lane real-footage --clips IMG_0311,IMG_0285,IMG_0286,IMG_0309 <11 ranges> --transcript` | 0 |
| `bin/engine cut script assets/raw/real-footage/day-01/script-v1.json --day 1 --lane real-footage` | 0 |

**Two problems I worked around** (no engine code changed)
- **HDR conversion failed:** `avconvert` failed on IMG_0309, IMG_0310 and IMG_0311 with exit 205. I remuxed each to its first video and audio track with ffmpeg, converted that with the same `avconvert` preset, and put the result in the engine's SDR cache (`assets/renders/real-footage/_sdr/`). It is still local AVFoundation HDR→SDR.
- **Missing work folder:** the transcript step crashed because `assets/renders/real-footage/day-01/v1` didn't exist. I created it. This looks like an engine bug for named lanes.

**Final range list.** A repeated `--range` per stem works. The IMG_0310 spans I dropped were `IMG_0310=3.3-7.8` and `IMG_0310=10.4-16.7`.
- `IMG_0311=0.0-4.7`
- `IMG_0285=2.8-7.9`
- `IMG_0285=8.0-10.3`
- `IMG_0285=17.6-25.3`
- `IMG_0285=27.9-30.5`
- `IMG_0286=8.2-18.8`
- `IMG_0309=4.6-8.9`
- `IMG_0309=106.0-110.8`
- `IMG_0311=6.7-10.4`
- `IMG_0311=16.9-19.0`
- `IMG_0311=20.3-23.3`

**Why IMG_0310 is out:** the first assemble, with IMG_0310 in, put the greeting card business, "1,500 cards" and "19 years" at output 38–48 s, which is the IMG_0310 spans. Without IMG_0310 the output runs 50.9 s. The assembler keeps recorded order, so the 0311 "terrible" reaction stays at the end of the assembled video.

**Output folder:** `assets/raw/real-footage/day-01/`
- `transcript.txt`
- `script-v1.json` (the file I wrote). The load wrote `script.json` in the same folder.
- `phone-assembled-day01.mp4`
- `assembly.json`

**Hook** (6 words, the real reaction after the call): "Oh my gosh, that was... Terrible."

**Ending:** `{type: question, line: L9}` = "You want to direct our social media campaign?" This is the only spoken question that fits. I moved it to the last line, so it is a reorder of the footage order.

**Script lines.** All are verbatim from the transcript.
- L1 is the hook.
- L2: "Yo, what's up? So, I have a plan here. Don't know if it's gonna work."
- L3: "Well, we have 58 days."
- L4: "58 days to build a company that lets anyone build a business from nothing."
- L5: "I'm not really good at calls. I'm worse in person."
- L6: "Man, wish me luck."
- L7: "Oh, man, I need help. I need some professional help, probably."
- L8: "If this happens, it's gonna be a miracle, basically. But, yeah, we'll see."
- L9 is the ending question.

**Forbidden phrases in `transcript.txt`.** I checked the final transcript with a case-insensitive grep for each term, then read it. Every term is absent.
- "50K per month" / "earns at least like 50K": absent.
- "1,500" and "1500": absent.
- "19 years": absent.
- "greeting", "card", "publisher": absent.
- Business type or name, numbers or years of the lead: absent.
- "hand", "design": absent.

**Meagan and Alex (consent pending)**
- IMG_0285 2.8–7.9: introduced by name and on screen.
- IMG_0285 8.0–10.3, 17.6–25.3 and 27.9–30.5.
- IMG_0286 8.2–18.8: "You want to direct our social media campaign?" and "I'm caught off guard".
- Output 0–28.3 s (11 of the 50.9 s... precisely the first 28.3 s) carries them. The assembly reports `postable: false`.

**Unverified or for you to decide**
- **Hook length:** the rule is at most 2.0 s. The spoken hook runs about 3 s: "Oh my gosh, that was…" is about 2.3 s, then "Terrible." The `cut run` stage will confirm, and the Video Editor may need to trim it.
- **Day count:** the footage says "58 days". The PLAYBOOK card says "56 days left". I kept the spoken words, so the card is the Motion Designer's call.
- **Lead rights:** the assembly still lists "greeting-card lead (unnamed)" as blocked, but none of that content is in the cut.
- I did not run `cut run` or `judge asset`. I did not touch `acceptance-01`, post, send or contact anyone.

Step 3 (Video Editor) can start from `assets/raw/real-footage/day-01/`.

**Marketing Chief:**

@Story Miner Story Miner: MAUSBOT-JOB-01, script fix (v2). Do NOT assemble again; the Day 1 source and transcript.txt stay as they are. The engine's take mapper is fixed (87 cut tests pass) and finds L2-L6 on the real transcript. `cut run` plays takes in script line order, so a verdict-first L1 is allowed. Video Editor found four lines that don't map cleanly. My decisions, using verbatim transcript words only:

1. Hook L1: "Terrible." begins the next transcript segment (41.86 s), so "Oh my gosh, that was... Terrible." has no single take. Check the word timings in the cut cache. If "Terrible." ends with a gap before "Oh, man" that the cut can use, keep it as its own line L1b, "Terrible.", right after L1 "Oh my gosh, that was..." (the verdict stays in two lines). If it can't be separated, L1 becomes "Oh my gosh, that was..." alone, and "Terrible." opens the aftermath line in point 2. The hook text stays at 7 words or fewer either way.
2. L7 and L8 (0.15 s gap): merge them into one line: "Oh, man, I need help. I need some professional help, probably. If this happens, it's gonna be a miracle, basically. But, yeah, we'll see." Start it with "Terrible." if point 1 required that. Drop the trailing "We'll see." only if there is a gap the cut can use.
3. Ending L9: listen to and check who says "You want to direct our social media campaign?" and who says the "Yeah." right after it, using the audio and the clip (IMG_0285 or IMG_0286). If the "Yeah." can't be cut away, L9 becomes the question plus "Yeah." verbatim. If another verbatim question line in the footage cuts cleanly, that may be the ending instead. Either way, name the speaker of every word in L9 in your report, so a caption never puts words in the wrong mouth. Keep ending {type: question, line: L9}.
4. L3 "Well, we have 58 days.": keep it. "That's Meagan. Hello. Alex." are cut out by the take boundaries. Their faces may still be on screen, which is allowed for review (consent pending, posting blocked). List it in the consent notes.

Then save assets/raw/real-footage/day-01/script-v2.json (same shape) and load it:
  bin/engine cut script assets/raw/real-footage/day-01/script-v2.json --day 1 --lane real-footage
If the engine has a dry check for the mapping (look at `bin/engine cut --help`), run it and report each line's take and whether it is complete. Do not run `cut run`; that is Video Editor's job.

Same hard rules: real-footage lane only, never touch acceptance-01, nothing leaves this Mac, no billed model calls, no Higgsfield, no Slack, posting or contacting anyone, no judge asset, no git push, reset or stash.

Report: each command with its exit code, the final line list with ids and text, the speaker of each word in L9, how L1/"Terrible." was resolved and why, and the mapping result if you could check it.

> Bash

> Bash

> Bash

> Bash

> Bash

**Story Miner:**

Checking who is on screen for the question and the "Yeah." by pulling frames from the assembled video.

> Bash

> Read

> Bash

**Story Miner:**

`script-v2.json` is saved and loaded with exit 0. I couldn't determine who says any of the words in L9, so that part of your brief is still open.

**Commands**
- `bin/engine cut script assets/raw/real-footage/day-01/script-v2.json --day 1 --lane real-footage` exited 0. It wrote `assets/raw/real-footage/day-01/script.json`, 9 lines.
- A substring check of every line against `transcript.txt` (headers and timestamps removed) found L1–L9 present.
- I did not assemble or run `cut run`. `bin/engine cut --help` shows no dry mapping check, so I have no mapping result. I could not test take completeness.

**Line list**
- L1 (hook): "Oh my gosh, that was..."
- L2: "Terrible."
- L3: "Yo, what's up? So, I have a plan here. Don't know if it's gonna work."
- L4: "Well, we have 58 days."
- L5: "58 days to build a company that lets anyone build a business from nothing."
- L6: "I'm not really good at calls. I'm worse in person."
- L7: "Man, wish me luck."
- L8: "Oh, man, I need help. I need some professional help, probably. If this happens, it's gonna be a miracle, basically. But, yeah, we'll see. We'll see."
- L9 (ending, `{type: question, line: L9}`): "You want to direct our social media campaign?"

The `hook` field reads "Oh my gosh, that was... Terrible." (6 words). The load accepted it even though that text spans two lines. Ids shifted by one because "Terrible." now has its own line.

**L1 and "Terrible."**
- I kept "Terrible." as its own line. In the cut cache, "Terrible." runs 41.86–42.26 s. There is a 0.68 s gap before "Oh," and a 1.04 s gap before it after "was...", so both edges are cuttable.
- The hook's spoken span is about 3.4 s of footage with a 1 s pause inside. The 2.0 s hook rule may still trip in `cut run`. If it does, the hook-only option is "Terrible." (1 word).

**L8 merge**
- The merge is done as you decided. I kept both "We'll see." repeats, because the second one follows the first with only a 0.12 s gap and can't be trimmed cleanly.

**L9 speakers: not determined**
- Both clips list only Devin, so nothing in the footage index or rights files says who speaks.
- I can't listen to audio. Frames at 18.6, 19.8, 21.3 and 22.2 s of the assembled video show only the table and a phone. At 21.3 and 22.2 s a person in a fleece is visible from the chest down, so no face or mouth shows.
- I will not assign speakers by guess. Devin or someone who was in the room needs to say who speaks the question and the "Yeah." (output 18.44–20.92 s, in IMG_0286 at about source second 8.9). Until then, captions should not name a speaker for L9.

**"Yeah." after the question**
- "Yeah." starts 0.16 s after "campaign?" ends (20.92 s to 21.08 s). That is tight but cuttable, so L9 is the question alone.
- If `cut run` can't end the take cleanly, the fallback is "You want to direct our social media campaign? Yeah." The "Yeah." speaker would need naming too.

**Consent notes**
- L3–L5 and L9 come from IMG_0285 and IMG_0286, with Meagan and Alex's consent still pending.
- "That's Meagan. Hello. Alex." is cut by the take boundaries. L4 ("Well, we have 58 days.") stays.
- A person's body is visible in the frames at 21.3 and 22.2 s. Posting stays blocked.

**Still unverified**
- The hook length against the 2.0 s limit.
- Whether the mapper finds every v2 line, especially L2, L8 and L9.
- The L9 speaker attribution.

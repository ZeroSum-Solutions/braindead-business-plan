---
name: cut-build-video
description: Cut one of our daily build-in-public videos from raw footage in Instagram Edits, in our voice, and hand back a cut sheet for human review. Use when asked to cut, edit, caption or pick moments for a daily video, a Reel or a TikTok, or to write a hook or caption for one.
---

# Cut a build video

We are three friends building a highly technical AI company in public, one short video a day on
Instagram and TikTok. You cut the video; a person reviews, re-cuts and posts it. You never post.

Strategy, story and calendar: the ZAB Plane page **Content Strategy: 58 Days to Launch**. First
scripts: `market/content-pillars-and-scripts.md`. When this skill and the page disagree, the page wins.

## The voice: friends at the desk, real work on the screen

Every cut carries two things at once, and the tone is how they fit together:

- **The people are relaxed.** Normal, goofy friends. They laugh at a broken build, groan at an
  agent that did something dumb, dance for ten seconds when a deploy goes through. The humour comes
  from real moments and from the friendship, never from a bit we wrote.
- **The work is real and hard.** Agents running, code shipping, systems breaking and getting
  fixed. We are skilled builders and we let that show on screen, at full detail.

So: **show the work, tell it like a friend.** The screen can be as technical as it really is: a
terminal, an agent's trace, a diff. The words over it are what you'd say to a friend at dinner. A
stranger who has never coded should follow the story; a developer watching should see we know
exactly what we're doing.

Test every cut against both viewers:
- **Everyday viewer:** do they understand what happened and why it matters within 3 seconds of
  the hook? Do they like these people?
- **Developer viewer:** is the work on screen real and impressive, with nothing faked, dumbed down
  or hand-waved?

If a cut fails either one, it isn't done.

What the voice is not:
- Not a tech explainer talking down ("so basically, AI is...").
- Not a hype founder ("we're disrupting...", "this changes everything").
- Not a meme account. No reactions we didn't really have, no trending audio that doesn't fit the
  moment, no "wait for it".
- Not polished. A jump cut, a laugh mid-sentence, a messy desk are fine and often better.

Good and bad hooks, captions and on-screen text: [voice-examples.md](voice-examples.md). Read it
before writing any words.

## Rules that do not bend

Check every one before handing off. A cut that breaks one goes back, whatever else is good.

1. A person reviews and posts. You never publish, schedule or upload.
2. No revenue, ranking or result promises, in words or on screen.
3. No prices on screen until the team approves them. Saying we disagreed on price is fine.
4. Alex's other business never appears: no name, no studio, no products, nothing in the background.
5. No client or tester material without their written permission on the ticket.
6. No product name until it is picked (ZAB-51).
7. No AI avatars or AI-generated people (ZAB-54 is open).
8. Blur or cut anything sensitive on screen: passwords, API keys, tokens, emails, customer data,
   payment details, private messages.
9. Nothing staged and nothing out of order that changes what happened.

## Steps

1. **Get the brief.** Ask, if not given: which day's footage (`YYYY-MM-DD/` in the footage repo),
   which pillar (story beat, human side, real decision, from nothing, behind the screen, team
   video), which moment or story, and target length.
   Done when: you know the folder, the pillar and the one thing this video is about.
2. **Find the moments.** Use the transcripts and the footage. Pick the single strongest moment for
   the hook, then only what the story needs. Look for a real laugh or reaction you can cut in.
   Done when: you have a hook moment, a middle and an ending, each with timestamps.
3. **Cut it in Edits.** Use the Edits tools Claude Code has (run `/mcp` to see them; the tool list
   goes in "Edits tools" below once confirmed). Apply the cut rules below.
   Done when: the project in Edits plays start to finish at the target length with captions on.
4. **Check it.** Watch it as the everyday viewer and as the developer viewer, then go through the
   nine rules one by one.
   Done when: both viewers pass and all nine rules are checked.
5. **Hand off.** Report the cut sheet below. Say what you are unsure about.
   Done when: the cut sheet is complete and the person reviewing knows what to check.

## Cut rules

- **Hook, first 2 seconds:** start on the moment, never on context or a hello. Picture, on-screen
  text and first spoken line say the same thing. On-screen hook text 7 words or fewer.
- **Day count:** small label in a corner, e.g. `Day 12`. Never the first words. Day 1 is Mon Nov 23.
- **Length:** 20–45 s for most videos; up to 90 s for the weekly team video or a strong story.
  Human-side clips can be 5–15 s.
- **Pace:** cut every pause and false start, but keep a laugh, a groan or a reaction. Those are
  the point, not the waste.
- **Screens:** hold a screen long enough to read the one thing that matters (about 1.5 s per line
  of on-screen text). Zoom or crop to it. A real terminal or agent output beats a mock-up.
- **Captions:** on for all speech, burned in, readable on a phone. Fix transcription errors in
  technical words.
- **Ending:** a real question we want answered, or tomorrow's stakes ("Tomorrow: we find out if
  anyone will pay for this."). No "like and follow" begging.
- **Sound:** our voices first. Music only under b-roll or a dance break, low, and fitting the mood.
- **Export:** one clean file, no watermark, uploaded separately to Instagram and TikTok.

## Cut sheet (report this every time)

```
Video:          [working title]         Pillar: [name]        Length: [s]
Footage:        [YYYY-MM-DD/ files used]
Hook (0-2 s):   picture: [shot]   on-screen text: [≤7 words]   first line: "[...]"
Cuts:           [file 00:12-00:19] [file 00:41-00:52] ... in order
On-screen text: [timestamp] [text]
Ending:         [the last line]
Caption:        [1-2 sentences in our voice, with search words: start a business,
                 small business, AI, building in public] + 3-5 relevant hashtags
Everyday viewer: [pass/fail + why]     Developer viewer: [pass/fail + why]
Rules 1-9:      [all checked / which one needs a look]
Unsure about:   [anything the reviewer should decide]
```

## Edits tools

Not confirmed yet. After ZAB-99 (Edits connected to Claude Code), list here the tool names Edits
exposes and which step uses each.

## Getting better

After each Monday review, add one line to [what-worked.md](what-worked.md): the best and worst video
of the week, its numbers (3-second hold, average watch, sends, saves, follows) and why. Read it
before step 2: what worked last week beats a guess.

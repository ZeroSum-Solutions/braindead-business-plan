# Voice

Version 0.1.0-prename. Source of truth for tone: `.claude/skills/cut-build-video/SKILL.md` and `voice-examples.md`. This file is the short form that the motion blocks, the captioner and the QC gate read.

## One line

**Show the work, tell it like a friend.** The screen is as technical as it really is. The words over it are what you would say to a friend at dinner.

## Two viewers, every time

1. Everyday viewer: understands what happened and why it matters within 3 seconds of the hook, and likes these people.
2. Developer viewer: sees real, impressive work. Nothing faked, dumbed down or hand-waved.

## On-screen text rules (enforced by blocks and QC)

| Rule | Value |
|---|---|
| Hook | 7 words or fewer, visible by 0.5 s, held to at least 1.5 s |
| Day label | small, corner, `DAY 12`, never the first words |
| Captions | 56 px or more, contrast 4.5:1 or more, 2 lines max, inside `safe-zones.json` |
| Sentence case | yes. No ALL CAPS sentences. Mono uppercase is for small labels only (`DAY 04`, `LOWER THIRD` kickers) |
| Numbers | keep real ones (214 checks, four agents). Drop jargon around them |
| Emoji | none |
| Punctuation | plain. One full stop or none. No exclamation marks |
| Ending | a real question we want answered, or tomorrow's stakes. Never "like and follow" |

## Words we use

build, ship, break, fix, agent, the work, we, three friends, in public, day N, check, test, deploy, "we don't know yet".

## Words we do not use

disrupt, revolutionize, game-changer, "this changes everything", "stay tuned", "let me explain", "so basically", "wait for it", hustle, grind, 10x, passive income, guaranteed, "make money", "get rich", "AI-powered" as a selling line, "the future of".

## What the voice is not

Not a tech explainer talking down. Not a hype founder. Not a meme account. Not polished: a jump cut, a laugh mid-sentence and a messy desk are fine.

## Hooks that pass (shape, not scripts)

- Starts on the moment, never on context or a hello.
- Specific beats general: "It's 11:40 p.m. and the build has failed nine times."
- Stakes, not hype: "Three friends, 53 days, and a company that doesn't have a name yet."

All examples in `voice-examples.md` are invented tone samples. A hook must come from what is in the footage.

## Humour

Yes: laughing at ourselves, the agents, the hours. No: jokes at a customer's, tester's or another company's expense; mocking people who do not code; anything that needs a developer to land.

## Sensitive on screen

Blur or cut passwords, API keys, tokens, emails, customer data, payment details, private messages. See `claims.md` rule 8.

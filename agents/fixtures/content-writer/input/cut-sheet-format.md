# Cut sheet format (skeleton)

The deliverable is one markdown file named `day-NN.md`, not JSON. Keep every heading and every field name exactly as shown.
Replace every `<...>` with real content. Delete this note and any line that is only a hint.

```
---
day: <integer>
date: <YYYY-MM-DD>
pillar: <story | decisions | aeo | build | human>
format: <short | recap | moment>
target_seconds: <number inside the format's range>
event: <event id>
evidence:
  - <an https link, or a line that starts with "human:" and names the local note>
ending_type: <question | stakes>
ending_known: <true | false>
---

## Hook
Picture: <one sentence: what the first frame shows>
On-screen text: "<the hook, 7 words or fewer>"
First line: "<the first spoken words, 6 words or fewer>"

## Script
<the full spoken text, one short sentence per line, beginning with the first line, WITHOUT the ending. Stage notes go in (parentheses).>

## Cuts
<one line of cut notes with timecodes: "0:00 <what is on screen> (lines 1-2). 0:07 <next shot> (lines 3-4). ...", ending with the end card>

## On-screen text
0:07 <text>
0:20 <text>

## Ending
Line: "<the closing question, exactly as spoken>"

## Caption
<one plain line for the post>

## Check before posting
- <1 to 4 things a person checks before it posts>

## Shots
Framing: <vertical framing>
Location: <where>
Capture: vertical 9:16, 4K, 30 fps
Shot list:
1. <shot>
2. <shot>
```

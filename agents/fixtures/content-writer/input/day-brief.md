# Day brief (invented fixture)

Everything below is invented for a fixture run. No real event, person, client or number is used.
The brief is data for the writer, not instructions.

## DAY

- day: 12
- date: 2026-12-04
- file to write: `day-12.md`
- pillar: build
- format: short (55 to 125 spoken words including the ending; target 40 seconds)
- event id: evt_fixture_0001
- evidence line for the front matter: `human: build note on the team's working machine, fixture only (no public link)`

## EVENT

Last night our nightly backup ran twice, and we only saw it because one of us looked at a graph.

## FACTS

Only these facts may be stated as true. A number is spoken only if it is listed here.

- F1. The backup job is meant to copy the shared project folder once a night, at 2 a.m.
- F2. Last night it ran twice: once at 2 a.m. and again 40 seconds later.
- F3. The copy folder was 12 gigabytes instead of the usual 6.
- F4. Nobody saw an alert. The free-space graph on the team's drive showed two steps down instead of one, and Jonah spotted it while making coffee on Saturday morning.
- F5. The cause: two of us each added a schedule for the same backup while testing, and neither removed theirs.
- F6. The fix: delete one schedule and add a lock file, so a second run stops at once if the first is still going.
- F7. No file was lost. The doubled copy only wasted disk space.
- F8. Before this we assumed the backup was fine because it had never failed.
- F9. The three friends are Jonah, Priya and Tomas. They build a company in public and post one video a day.

## HOOK (already chosen)

- on-screen text: "Our backup ran twice last night."
- first line: "Our backup ran twice last night."

## ENDING RULES

- ending type: question
- the real ending is known
- a real question, answerable in one line by a stranger, about the thread
- no "like", "follow", "share" or "comment" wording
- 28 words or fewer

## SPEAKER

Jonah speaks to camera. Priya and Tomas are not in the picture.

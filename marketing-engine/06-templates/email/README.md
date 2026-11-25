# Email templates

- `footers.json`: the opt-out line for each kind, the cold postal address (a fixture until a person supplies the real one) and the cold unsubscribe templates. `engine email build` appends them; a draft cannot omit them.
- `blockers.json`: ZAB-51 (sending domain), ZAB-40 (mail identity) and ZAB-41. Cold mail is refused until a person marks each `cleared` with evidence. Agents do not clear them.
- `segments.json`: the segments, their sequence length and their one ask.
- `fixture-directory.json`: reference to address for `.invalid` fixtures only. Real addresses live in a private file named by `ZS_EMAIL_DIRECTORY` and never in this repo.
- `draft-skeleton.json`, `cold-skeleton.json`: the source layout for a draft. Fill it, run `engine email build`, then `engine email lint`.

Release path: lint, evidence check, review, a person approves the exact bytes in Slack (the gate), then `engine email send --execute` writes one item to the outbox. Nothing here sends mail.

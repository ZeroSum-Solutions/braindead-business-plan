# links

Checks that every outside link in a built digest is live.

**Owner: P03 (intel and digest).** P03 built it because its done check needs it. `01-plan/WORKLIST.json` does not list
`03-pipelines/links/` under any package yet; the orchestrator should add this line to P03 `files_owned`:
`/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/links/`. The owner keeps the CLI exit-code
test (`tests/test_links_check.py`, class `CliExitCodes`): exit 0 only when dead is 0, exit 1 on any dead link, exit 2 with no links.

## Commands

    bin/engine links check [--dir DIR] [--file F] [--out FILE] [--json]    # exit 0 only when no link is dead

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 collect | `links/check.py` | `digest.json` links, every URL in `digest.md` and `digest.html` | url to where-found map | links | none |
| 2 check | `urllib` GET (64 KB), YouTube watch links via oEmbed | the URLs | ok, walled or dead per URL, retried once on 5xx or no answer | links | none |
| 3 write | `_lib.atomic` | verdicts | `<dir>/link-check.json` and a count line | links | none |

## Rules

- Dead = 404, 410, other 4xx, 5xx after a retry, DNS failure, refused connection, timeout after a retry, or a plain http link.
- Walled = 401, 403, 429, 999: the site refuses anonymous clients. Listed, never hidden, never counted as ok.
- Only outside links in the digest are read; nothing is fetched from a page's own embedded data.

## Done check

`bin/engine links check` prints `dead: 0` and exits 0; `link-check.json` lists every URL with its status.

# Attribution

`zs_aeo` is our own code (stdlib Python, no dependencies). It reimplements ideas from the tools below.
No source files were copied. Crawler user-agent names are public facts.

| Tool | Licence | What we took (as an idea) |
|---|---|---|
| elmohq/elmo | MIT | Judge a mention on the answer only; multi-engine targets with an online/search flag; share of voice over a competitor list |
| rubenmarcus/aeo.js | MIT | Five 20-point categories; AI crawler access matrix; citability and schema checks |
| onvoyage-ai/gtm-engineer-skills | MIT | llms.txt validity, RSS/Atom detection, freshness signals, prioritised fixes list |
| anyin-ai/aperture | MIT | Tracking through OpenAI-compatible subscription proxies; brand, alias and competitor model |
| hellowalt/aeo-radar | MIT | Idea of reading a web UI answer (done here through EGO Lite capture scripts, not a Playwright profile) |
| AI2HU/gego (GPL-3.0), databluedev/searchmirror (AGPL-3.0) | copyleft | Tested only. Nothing reused. |

Test-only tools never ship. See `research/06-aeo-tools/README.md` for the runs.

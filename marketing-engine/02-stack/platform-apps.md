# Platform apps: status

No platform app audit, extra account or paid retention service is a Day 1 dependency (SPEC section
10, rule 15). The engine never posts. A person posts from the native app and the engine reads the
URL they send back. This file records what each app gives the engine and what is not yet set up.
A person updates the status column; agents update only the evidence column, from a command result.

| App | What the engine uses it for | Access | Status | Evidence | Fallback until ready |
|---|---|---|---|---|---|
| Instagram (Reels, carousels) | Post by hand; insights for metrics | Native app. Graph insights need an IG professional account and a read-only token | Not set up. Needs the person who owns the account | none yet | Poster pastes the 24 h, 48 h and 7 d numbers by hand, or sends a screenshot read by a vision model and confirmed by Jev |
| TikTok | Post by hand; metrics from the Monday Studio CSV | Native app, TikTok Studio export | Not set up | none yet | Poster sends the CSV weekly or a verified screenshot. No scraping |
| YouTube Shorts | Same MP4 as Reels, posted by hand; RSS and Analytics for reads | Native app; RSS needs no key | Not set up | none yet | RSS read only; Analytics by hand |
| LinkedIn | Drafts only | none | Drafts only until the daily loop proves itself | none | Drafts in `data/` for a person to paste |
| X | Live signals read through Grok | `grok-subscription` | Read only | none | none needed |
| Slack `#agent-inbox` | Review cards, daily brief, link drops, approvals | `zs-slack inbox` | Working for the four agent channels | `zs-slack` posts to inbox, alerts, prs, bugs need no approval | Plane comment |
| Plane ZAB | Ticket per reviewable asset | `zs-plane` | Working | tickets ZAB-n | none |
| Grok Bot (grok.com) | Phone capture: "save this creator or link" | Slack `#agent-inbox` | Working; never merges, sends or spends | none | Link by hand into Slack |
| NotebookLM Second Brain | Research store for top outlier transcripts, where rights allow | `~/bin/notebooklm` | Working | none | local files in `00-research/` |
| OpenMausBot | Sandboxed pilot only (package P12); not on the critical path | local clone | Not started | none | none needed |

## What the engine stores about a platform

Only what a person gave it: a post URL, a platform label, metric readings with source, timezone
and window. Missing metrics stay empty (never zero). No platform password, cookie or token is
stored in this repo; a token, when one exists, lives in ZS Vault.

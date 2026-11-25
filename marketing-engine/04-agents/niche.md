# Niche

version: niche-v1.0.0 (2026-11-19). The intel scout, the digest and the idea generator read this file. A person
changes it; an agent proposes a change in the weekly review and does not edit it.

## What we make

Short vertical videos that show a small team building a business run by agents, in public, day by day. The screen
is real work. The words are what you would say to a friend. Two viewers, every time: an everyday viewer who
understands the stakes in 3 seconds, and a developer who sees real work.

## Core topics (the digest keeps these first)

AI agents that do real work for small businesses; building in public and founder decisions; getting found by AI
answers (AEO); agent tooling and protocols; developer workflow with AI; short-form craft (hooks, pacing, proof).

## Adjacent (kept when the hook is strong)

Model releases that change what a small team can build; indie SaaS and automation for small business; AI video and
content tooling.

## Off (dropped, even when the numbers are big)

Get-rich-quick and income-claim content; celebrity and politics; crypto and trading; reaction and drama channels;
anything that needs a claim we cannot show on screen.

## Pillars

story, decisions, aeo, build, human. Definitions live in `03-pipelines/intel/seeds.json` (`pillars`). Every idea
names one.

## Watchlist rule

20 creators who make short or mid-length videos on the core topics, chosen from public channels. The agent proposes;
a person approves by replying `approve <digest>` in the Slack card thread (`bin/engine intel watchlist request` posts it; `watchlist approve` reads the reply back). Until then every
row from them says `proposed`. TikTok and Instagram creators are added by a person through `data/inbox.txt`; the
engine never scrapes those platforms.

## What counts as an outlier

A post whose views are 2x or more the median of at least 5 settled peers (3 or more days old) from the same creator.
10x or more is exceptional. A mixed-format pool is marked provisional. Copying a title or a script is not allowed:
a hook is a structure we learn from, in our own words, on our own footage.

## Tone for anything we write

`05-brand/voice.md` and `05-brand/claims.md`. No hype words, no emoji, no price or income claims.

# Proposed creator watchlist (waiting on a person)

Status: 20 of 20 creators are `proposed`. The intel run reads them only with `--include-proposed`, so every outlier in the digest comes from a proposed list. No creator is `active` until a person approves the list.

## What the person must do

Read the 20 names below. Then open the card in Slack #agent-inbox (ts 1795093578.947039) and reply in its thread with `approve 5282fef548ec` (the digest of this exact list of channel IDs). Only a person listed in `05-brand/people.json` counts; a bot reply, an edited reply, a typed name or a different digest is refused. An agent then runs `bin/engine intel watchlist approve`, which reads the thread back and checks the author; it takes no `--by` and no `--ref`. To change the list, tell an agent first: a new card has a new digest. After approval, `bin/engine intel run` (no flag) uses only active creators, and `bin/engine intel stats` shows the creators line as `active: 20`.

## The 20 proposed creators

| # | Handle | Channel |
|---|---|---|
| 1 | StarterStory | https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA |
| 2 | GregIsenberg | https://www.youtube.com/channel/UCPjNBjflYl0-HQtUvOx0Ibw |
| 3 | MyFirstMillionPod | https://www.youtube.com/channel/UCyaN6mg5u8Cjy2ZI4ikWaug |
| 4 | ycombinator | https://www.youtube.com/channel/UCcefcZRL2oaA_uBNeo5UOWg |
| 5 | danmartell | https://www.youtube.com/channel/UCA-mWX9CvCTVFWRMb9bKc9w |
| 6 | AlexHormozi | https://www.youtube.com/channel/UCUyDOdBWhC1MCxEjC46d-zw |
| 7 | CodieSanchezCT | https://www.youtube.com/channel/UC5fI3kxC-ewZ6ZXEYgznM7g |
| 8 | Kallaway | https://www.youtube.com/channel/UCnl8_0CEX3mRPMeg4_xEF9w |
| 9 | levelsio | https://www.youtube.com/channel/UCSw5U1MuzDED2Nvlx9m65-Q |
| 10 | rileybrown | https://www.youtube.com/channel/UCDSIX7D8QvF9D45n_lKEhXQ |
| 11 | AIJasonZ | https://www.youtube.com/channel/UCrXSVX9a1mj8l0CMLwKgMVw |
| 12 | nateherk | https://www.youtube.com/channel/UC2ojq-nuP8ceeHqiroeKhBA |
| 13 | LiamOttley | https://www.youtube.com/channel/UCui4jxDaMb53Gdh-AZUTPAg |
| 14 | NickSaraev | https://www.youtube.com/channel/UCbo-KbSjJDG6JWQ_MTZ_rNA |
| 15 | mreflow | https://www.youtube.com/channel/UChpleBmo18P08aKCIgti38g |
| 16 | matthew_berman | https://www.youtube.com/channel/UCawZsQWqfGSbCI5yjkdVkTA |
| 17 | ColeMedin | https://www.youtube.com/channel/UCMwVTLZIRRUyyVrkjDpn4pA |
| 18 | JulianGoldieSEO | https://www.youtube.com/channel/UCGpsgNbzdF7BECCVbB1COHw |
| 19 | NateBJones | https://www.youtube.com/channel/UC0C-17n9iuUQPylguM1d-lQ |
| 20 | theo | https://www.youtube.com/channel/UCbRP3c757lWg9M-U7TyEkXA |

Each row carries a source URL and a rights note in `03-pipelines/intel/watchlist.json`. Data used: public channel RSS metadata only (title, views, publish date).

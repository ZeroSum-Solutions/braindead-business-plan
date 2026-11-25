# Week one: which offer each video points to

Written 2026-11-19 for the week of Mon 2026-11-23 to Sun 2026-11-29. Source of truth: `BRIEF.md`
section 3. When this file and the brief disagree, the brief wins.

Nothing in this file is sent or posted. Each post still needs a person's approval of the exact
file and text. Prices are not shown on screen or in speech while `05-brand/brand.json` has
`price_approved: false`.

## The two offers

| Key | Offer | Who it is for | Brief source | Where the viewer goes | Destination tested? |
|---|---|---|---|---|---|
| `new_business_launch` | Agency Launch Kit for solo operators (site, portfolio, booking, AEO setup, social profiles). Founding price for the first 3 clients in exchange for case-study rights. Later: the self-serve portal (Jan 27). | People starting a business alone who sell a product or themselves as a service | BRIEF.md section 3, "Prices for solo operators (ZAB-7)" and "Who we serve" | **TODO: no destination exists.** `https://zerosumsolutions.com/start` and `https://zerosumsolutions.com/launch-kit` return 404 (checked 2026-11-19). The page is ZAB-38, "Publish the solo offer and booking page" on zerosumsolutions.com, cycle W2 (Nov 24-30), not done. | No |
| `established_studio` | The studio ladder for businesses that already run: read-only check, website audit, assessment, first workflow, Care | Owners of established small businesses | BRIEF.md section 3, "Price ladder for established businesses" | `https://zerosumsolutions.com/book` (free 30-minute call with Devin) | Page HTTP 200, booking unverified. The page and its booking widget returned HTTP 200 on 2026-11-19. **No booking was made end to end. TODO: test it** (see below). |

The AEO page draft `07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md`
sells the established studio and starts with the same free call. It is the right page for
`established_studio` viewers. It is the wrong page for new-business viewers (audit missing item 8).

## Asset routing

| Asset | Slot | Offer | Viewer action in week one | Destination |
|---|---|---|---|---|
| W1-01 Three friends, one deadline | 1 | `new_business_launch` | Answer the question in the post. No link, no "link in bio". | TODO (none until ZAB-38 is live) |
| W1-02 Take 5 | 2 | `established_studio` | None. A person may add `/book` to the caption after the test booking passes. Not the profile link: that goes to the launch page. | `/book` once the test booking passes |
| W1-03 Picking a name | 3 | `new_business_launch` | Answer the question in the post. | TODO (none until ZAB-38 is live) |
| W1-04 Seventy hours, plus AI | 4 | `new_business_launch` | Answer the question in the post. | TODO (none until ZAB-38 is live) |
| W1-05 Where do I even start | 5 | `new_business_launch` | Answer the question in the post. | TODO (none until ZAB-38 is live) |
| W1-06 Would an AI name you | 6 | `established_studio` | None. `/book` in the caption after the test passes; a comment reply may point to the AEO page once it is live. | `/book` once the test booking passes |
| W1-07 After the call | 7 | `established_studio` | None. `/book` in the caption after the test passes. | `/book` once the test booking passes |
| W1-SP Every task on one board | spare | `new_business_launch` | Answer the question in the post. Replaces slot 7 only if W1-07 has no real update. | TODO (none until ZAB-38 is live) |

Count: slots 1, 3, 4 and 5 and the spare point to `new_business_launch`; slots 2, 6 and 7 point to
`established_studio`.

Rules for every asset:

- No "link in bio", "comment below" or any other begging line in speech, on screen or in the caption
  (`03-pipelines/script/rules.json`). A person may add a plain link to the caption at approval time,
  and only to a tested destination.
- A new-business viewer is never sent to `/book`. That page shows studio prices from $1,500 and
  $5,000 and would answer the wrong question.
- The success measures are booked calls and accepted work (BRIEF.md section 8), not views.

## Open TODOs (a person does each one)

1. **Test booking on `/book`.** Devin books one real 30-minute slot through the widget with his own
   address, checks that the confirmation mail and the calendar entry arrive, cancels it, and writes
   a receipt on the ticket. Until then `/book` is "reachable, not tested".
2. **Launch-offer destination.** ZAB-38: publish the solo offer and booking page on
   zerosumsolutions.com (cycle W2, Nov 24-30; needs a person). Until it is live and tested,
   new-business videos carry no link.
3. **Profile (bio) link.** Instagram and TikTok accounts are not set up yet (BRIEF.md section 7a).
   The bio link stays TODO. When there is only one link, it is the launch page, not `/book`.
4. **Founding slots.** Whether free build clients use the 3 founding slots is open (ZAB-53). No
   video mentions the founding price.

## Held drafts

| Draft | Recipient | Status |
|---|---|---|
| `drafts/lead-permission-HELD.md` | The greeting-card lead from the Nov 19 call. No address in the file. | HELD. A person decides whether to send it, from their own account. |
| `drafts/consent-ask-team.md` | Meagan and Alex, asked in person at the Mon Nov 23 review | IN-PERSON. Talking points only; nothing is sent. |

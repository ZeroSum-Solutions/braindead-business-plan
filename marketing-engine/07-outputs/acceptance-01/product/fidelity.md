# Fidelity: what the film draws and what it came from

Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.

## Source of the captures

- Source: `internal_rehearsal`, pilot build, invented business
- Build ID: `26a948cc7097` (Next.js build of `zs-business/apps/dashboard`), git head `638a492cc21275791decf473a742d346b67af1dd`, source clean: True
- Served build ID at capture: `26a948cc7097` (page sha256 `f309607be102e8f2`). Build problems: none
- Data: in-memory demo adapter (fictional tenant). The business, owner and customer are invented.
- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.

Behaviours checked against captured text: **15 of 15** ok. Required states: agents, approved-queued, draft-saved, inbox-list, phone-inbox, thread-open; unknown states: none; failed receipts: none.

## State `inbox-list` (scene s02-inbox)

- Receipt `R02`: click nav link Inbox at 2026-11-19T16:41:23Z, http://127.0.0.1:3231/inbox, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/inbox-list.png` (sha256 `256051c1e29de224`); DOM text `07-outputs/acceptance-01/product/capture/dom/inbox-list.txt` (sha256 `bbf4f6f8b6273196`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B01 | Every request sits in one conversation list, one thread per customer | dom: `Conversations`; `Linnea Castellanos`; `Teo Lindqvist`; `Noor Haddad` | ok |
| B02 | Each row carries status chips: who needs a reply, what is a draft | dom: `Needs reply`; `Needs review`; `Website visitor`; `1 draft` | ok |
| B03 | The page says what the inbox is | dom: `Website requests and your replies, one thread per customer.` | ok |

Simplified: Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.

## State `thread-open` (scene s03-thread)

- Receipt `R03`: click conversation Linnea Castellanos at 2026-11-19T16:41:24Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/thread-open.png` (sha256 `103b16afb386903e`); DOM text `07-outputs/acceptance-01/product/capture/dom/thread-open.txt` (sha256 `350115472aab2b2e`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B04 | The thread opens on the customer's own request, with their email | dom: `Linnea Castellanos`; `linnea.castellanos@example.com`; `Website request`; `Looking at sapphire halos.` | ok |
| B05 | The request carries the booked showroom visit | dom: `BOOKED SHOWROOM FOR`; `Fri, Nov 20, 3:00 PM` | ok |
| B06 | A reply box and a Save draft action wait below the request | dom: `Save draft`; `Saved as a draft first. You approve it before it is queued to send.` | ok |

Simplified: Subject line, attachment controls and the thread header toolbar are not drawn. The reply is typed in by animation, not by a live field.

## State `draft-saved` (scene s04-draft)

- Receipt `R04`: fill reply, click Save draft at 2026-11-19T16:41:27Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/draft-saved.png` (sha256 `3ea5d1c38caf993f`); DOM text `07-outputs/acceptance-01/product/capture/dom/draft-saved.txt` (sha256 `e36a529fdf284b5b`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B07 | The saved reply shows as a draft, with who drafted it | dom: `Draft`; `Hi Linnea, we have three sapphire halos set aside for your visit this week.`; `Drafted by mara@haldenrowe.example` | ok |
| B08 | Two choices wait on the saved draft, Discard and Approve and queue; approving is a separate action and the screen says it queues delivery | dom: `Approving queues it for delivery by email.`; `Discard`; `Approve and queue` | ok |
| B09 | Saving shows a notice (transient; held by the product's own spec) | source: `Draft saved. Approve it to queue it for delivery.` | ok |

Simplified: The full request bubble is kept at 16:9; the 9:16 and 1:1 cuts drop it to give the actions room. Subject field and sidebar are not drawn.

## State `approved-queued` (scene s05-approve)

- Receipt `R05`: click Approve and queue at 2026-11-19T16:41:29Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/approved-queued.png` (sha256 `779c80013180b5e9`); DOM text `07-outputs/acceptance-01/product/capture/dom/approved-queued.txt` (sha256 `119d77a55ac5aee0`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B10 | After the owner approves, the reply is marked Approved and queued | dom: `Approved and queued`; `Approved by mara@haldenrowe.example` | ok |
| B11 | The Approve action is no longer offered once it is queued | dom: `Approved and queued` | ok |
| B12 | Approving shows a notice (transient; held by the product's own spec) | source: `Approved. The reply is queued for delivery.` | ok |

Simplified: The cursor path and press ring are animated, not recorded. The cut drops the request bubble as in the draft scene.

## State `agents` (scene s06-agents)

- Receipt `R06`: click nav link Agents at 2026-11-19T16:41:30Z, http://127.0.0.1:3231/agents, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/agents.png` (sha256 `e99fd0bbe5b3f560`); DOM text `07-outputs/acceptance-01/product/capture/dom/agents.txt` (sha256 `41c5d0c8d926e9d6`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B13 | Helpers are listed with what each one does | dom: `Inquiry follow-up`; `Looks for website booking requests nobody has answered and drafts a follow-up email.` | ok |
| B14 | The page says nothing the helpers write reaches a customer until an owner approves it | dom: `Nothing they write reaches a customer until an owner approves it.` | ok |

Simplified: Only the first helper is drawn in full; the run history and the other helper cards are left out.

## State `phone-inbox` (scene s07-phone)

- Receipt `R07`: set viewport 390x844, click nav link Inbox at 2026-11-19T16:41:31Z, http://127.0.0.1:3231/inbox, viewport 390x844
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/phone-inbox.png` (sha256 `5999b797129d5980`); DOM text `07-outputs/acceptance-01/product/capture/dom/phone-inbox.txt` (sha256 `d5f2e06ffb164afe`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B15 | The same inbox renders at phone width (390x844) | dom: `Inbox`; `Website requests and your replies, one thread per customer.`; `Linnea Castellanos`; `Teo Lindqvist`; `Noor Haddad`; `Needs reply` | ok |

Simplified: A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.

## Jev check: capture against rendered frame

Each pair is the real screenshot and the frame of the film where the scene's end state is on screen, for every delivered version and format. Jev picks which description matches each image, among near-miss descriptions of other states. A pair is consistent when Jev's top choice is the true state for both images. `engine product check` re-derives every pair from the shipped files and the engine run log.

| version | format | scene | state | capture says | film says | consistent |
|---|---|---|---|---|---|---|
| v1 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v1 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.94) | yes |
| v1 | 16x9 | s04-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.96) | yes |
| v1 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.97) | phone-inbox (1.00) | yes |
| v1 | 1x1 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 9x16 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v2 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.94) | yes |
| v2 | 16x9 | s04-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.96) | yes |
| v2 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.97) | phone-inbox (1.00) | yes |
| v2 | 1x1 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 9x16 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |

Pairs consistent: **24 of 24**. Raw answers: `07-outputs/acceptance-01/product/jev.json`.

## Not recreated

The film draws no state that has no capture. It does not show the calendar, customer records, the site editor, billing or any helper run, and it says nothing about them. The label `SIMPLIFIED RECREATION` stays on screen in every scene.

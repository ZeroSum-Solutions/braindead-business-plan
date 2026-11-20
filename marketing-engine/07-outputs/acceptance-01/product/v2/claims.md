# Claims: every on-screen line, and what proves it

Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. An agent does not approve it.

## Claims and proofs

| id | claim | rests on | behaviours | proof | evidence ok |
|---|---|---|---|---|---|
| C01 | A customer asks; a person decides whether the reply goes to them: approve and queue it, or discard it. | Owner approval gate in the product | B04, B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B08, B09, B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it, and an owner approves a reply before it is queued. | Agents page statement and the draft-first reply box | B06, B08, B10, B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |

## Every line of words on screen

| scene | format | where | line | claim ids |
|---|---|---|---|---|
| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
| s01-hook | 16x9 | support | Drawn from real captures of the pilot build. | C01 |
| s02-inbox | 16x9 | headline | Every request, one place. | C02 |
| s02-inbox | 16x9 | support | Website requests and replies sit in one thread per customer. | C02 |
| s03-thread | 16x9 | headline | The request arrives with its context. | C03 |
| s03-thread | 16x9 | support | What the customer asked for, and the showroom visit they already booked. | C03 |
| s04-draft | 16x9 | headline | A reply is written, then it waits. | C04 |
| s04-draft | 16x9 | support | Saved as a draft first. Approving queues it for delivery by email. | C04 |
| s05-approve | 16x9 | headline | Nothing goes out until a person approves. | C05 |
| s05-approve | 16x9 | support | One tap on Approve and queue, and the reply is queued. | C05 |
| s06-agents | 16x9 | headline | Helpers draft. Owners approve. | C06 |
| s06-agents | 16x9 | support | Nothing they write reaches a customer until an owner approves it. | C06 |
| s07-phone | 16x9 | headline | The same inbox, at phone width. | C07 |
| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
| c01-hook | 1x1 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 1x1 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 1x1 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 1x1 | support | Saved as a draft first. | C04 |
| c03-approve | 1x1 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 1x1 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 1x1 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 1x1 | support | Owners approve what the helpers write. | C06 |
| c05-close | 1x1 | headline | A simplified recreation. | C08 |
| c05-close | 1x1 | support | Invented business. Name and price not shown yet. | C08 |
| c01-hook | 9x16 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 9x16 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 9x16 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
| c03-approve | 9x16 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 9x16 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 9x16 | support | Owners approve what the helpers write. | C06 |
| c05-close | 9x16 | headline | A simplified recreation. | C08 |
| c05-close | 9x16 | support | Invented business. Name and price not shown yet. | C08 |

Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.

## The nine rules, checked

| rule | what it says | how this film meets it |
|---|---|---|
| 1 | Agents never publish | The film is a file. Nothing is posted by this pipeline. |
| 2 | No result promises | No revenue, ranking, time or growth wording. HG7 scan clean. |
| 3 | No prices until approved | `price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING. |
| 5 | No tester material | Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter. |
| 6 | No product name until picked | `name_approved` is false. The close scene shows NAME PENDING. |
| 7 | No AI avatars or people | No person appears in any frame. broll-01 is a product shot with no person. |
| 8 | Blur sensitive material | Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`. |
| 9 | Nothing staged | The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`. |
| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |

## Machine gate (HG7)

- Strings scanned from the plans of all three formats: 1104
- Findings: 0
- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).

## Human tick (E2)

Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.

An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.

- Digest of this version: `0b63b14852ba`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)

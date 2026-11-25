# Agent readiness: booking and buying through AI assistants (ZAB-132)

Assistants are starting to act, not only answer: book a call, reserve a class, buy a product. A business is
ready when an assistant can read what it sells, what it costs and how to book or buy, without guessing.

## Built (2026-11-25)

- **Structured offers.** `services` in the facts file (name, description, price, "from" or flat, page,
  booking link) become `Service` nodes with an `Offer` and a `ReserveAction` in the fix bundle, on every
  platform the bundle reaches. Prices come only from the facts file.
- **Product feeds** (`feed`, ZAB-128): the Google Merchant format, which ChatGPT shopping also accepts once the
  merchant is onboarded.
- **Plain text for agents:** llms.txt and markdown twins where the platform allows them.

## Next, in order

1. **Our own site first, once it exists.** The new company has no website yet (its name is open, ZAB-51).
   When it launches, fill `services` (read-only check, audit, assessment, first workflow, Care) with the
   booking link, ship the bundle with the site, and track whether assistants quote the right price and link
   the booking page. Until then, alexsceramics.com is the test site.
2. **Booking endpoint (MCP).** A small read-only MCP server per client, generated from the facts file:
   `list_services`, `get_service`, `availability` (from the booking tool), and `book` that returns the booking
   link instead of booking directly. A direct `book` action comes later and only with the owner's approval of
   the exact action (BRIEF.md rule 6: agents do not write client data without approval).
3. **Assistant app platforms.** Apply where the client fits (ChatGPT merchants for products; apps for booking
   where the client's booking tool already has one). Applications are the owner's.
4. **Measure.** Add "book" and "buy" prompts to the tracking set ("book a pottery class in Portland") and count
   answers that link the booking or product page (measure, ZAB-131).

## Rules

- Prices, availability and policies only from the facts file or the client's live systems; never cached
  guesses.
- No action that spends the customer's money or changes the client's records without a person approving it.

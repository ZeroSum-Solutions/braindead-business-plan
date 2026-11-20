# Claims for crm-booking-inside-tools-you-already-use

Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.

HUMAN step (ZAB-69, Meagan): check each row against its evidence entry, then replace `[ ]` with `[x] Meagan YYYY-MM-DD`. For the logo and sameAs rows the person also confirms that the image is the studio's logo and that the GitHub profile is the studio's. Nothing is published until every row is ticked. `engine aeo lint --require-tick` then passes.

| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | Zero Sum Solutions, a business systems studio in Los Angeles, sets up one intake for enquiries, a discovery-call booking link and proposal reminders. | E1, E2, E3 | supported (Sol supported; Jev 0.86) | [ ] |
| C2 | The work happens inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website. | E4 | supported (Sol supported; Jev 0.94) | [ ] |
| C3 | It starts with three things. | E3 | supported (Sol supported; Jev 0.65) | [ ] |
| C4 | Form, email and LinkedIn enquiries land in one record, with an owner for each. | E5 | supported (Sol supported; Jev 0.94) | [ ] |
| C5 | A booking link for discovery calls writes each call to the same record. | E6 | supported (Sol supported; Jev 0.74) | [ ] |
| C6 | Each open proposal has a next step and a date, and its owner is reminded when it comes due. | E7 | supported (Sol supported; Jev 0.85) | [ ] |
| C7 | You start with a free 30-minute call with Devin. | E8 | supported (Sol supported; Jev 0.97) | [ ] |
| C8 | A read-only check follows: five hours on your own systems, with a live sample, a written go or no-go and a fixed quote. | E9, E10 | supported (Sol supported; Jev 0.78) | [ ] |
| C9 | Next comes the build, after you and Devin agree the tests the workflow must pass. | E11, E12 | supported (Sol supported; Jev 0.73) | [ ] |
| C10 | Then comes acceptance, with 30 days of defect correction afterwards. | E13, E14 | supported (Sol supported; Jev 0.76) | [ ] |
| C11 | You then approve the next milestone, keep it running with monthly support, or stop. | E15, E16 | supported (Sol supported; Jev 0.57) | [ ] |
| C12 | The aim is a working first workflow within four weeks. | E17 | supported (Sol supported; Jev 0.91) | [ ] |
| C13 | Dates depend on access to your systems and are set in your quote. | E18 | supported (Sol supported; Jev 0.95) | [ ] |
| C14 | Every project gets a fixed quote before work starts. | E19 | supported (Sol supported; Jev 0.92) | [ ] |
| C15 | The read-only check is paid at signing and counts toward the fee. | E20, E21 | supported (Sol supported; Jev 0.86) | [ ] |
| C16 | Hosting, model usage and software are billed at cost and disclosed before signing. | E22 | supported (Sol supported; Jev 0.97) | [ ] |
| C17 | You do not have to change software. | E23 | supported (Sol supported; Jev 0.87) | [ ] |
| C18 | There is no new system for your team to learn first. | E24 | supported (Sol supported; Jev 0.97) | [ ] |
| C19 | If one of the tools will not allow outside access, the read-only check finds that out before any build starts. | E25 | supported (Sol supported; Jev 0.90) | [ ] |
| C20 | Read-only access comes first, and write access comes only for a build you approved. | E26 | supported (Sol supported; Jev 0.96) | [ ] |
| C21 | It is for owner-led agencies and studios. | E27 | supported (Sol supported; Jev 0.68) | [ ] |
| C22 | It is not for a business that wants to replace all its software at once. | E28 | supported (Sol supported; Jev 0.94) | [ ] |
| C23 | It is not for a business that wants a fixed price for the whole business before anyone has looked at it. | E28 | supported (Sol supported; Jev 0.98) | [ ] |
| C24 | Zero Sum is Devin Wiggins, one person accountable from the first call to the handover. | E29 | supported (Sol supported; Jev 0.64) | [ ] |
| C25 | Devin scopes, builds and tests each project. | E30 | supported (Sol supported; Jev 0.98) | [ ] |
| C26 | AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships. | E31 | supported (Sol supported; Jev 0.96) | [ ] |
| C27 | You talk to Devin, who does the work. | E32 | supported (Sol supported; Jev 0.96) | [ ] |
| C28 | There are two exits. | E33 | supported (Sol supported; Jev 0.97) | [ ] |
| C29 | If your software blocks access during the check, the work stops there and you get the reason in writing. | E34 | supported (Sol supported; Jev 0.94) | [ ] |
| C30 | If the build fails the tests you agreed, Devin has 10 business days to fix it; if it still fails, that milestone's fee is refunded. | E35 | supported (Sol supported; Jev 0.97) | [ ] |
| C31 | [schema] name: the studio's own structured data names it Zero Sum Solutions, also called Zero Sum. | E2 | supported (Sol supported; Jev 0.59) | [ ] |
| C32 | [schema] description: Zero Sum is a business systems studio in Los Angeles that fixes the costliest workflow in an established business first, inside the software the business already pays for. | E1 | supported (Sol supported; Jev 0.88) | [ ] |
| C33 | [schema] address: the studio's own structured data lists Los Angeles, region CA. | E36 | supported (Sol supported; Jev 0.86) | [ ] |
| C34 | [schema] founder: the studio's own page data names Devin Wiggins as its founder. | E37, E29 | supported (Sol supported; Jev 0.82) | [ ] |
| C35 | [schema] areaServed: the studio works in person across Southern California and remotely everywhere else. | E38 | supported (Sol supported; Jev 0.80) | [ ] |
| C36 | [schema] areaServed: the studio's own structured data names the United States as an area served. | E39 | supported (Sol supported; Jev 0.57) | [ ] |
| C37 | [schema] offer: Zero Sum offers a website audit that says what holds the site back, in the order to fix it. | E40 | supported (Sol supported; Jev 0.68) | [ ] |
| C38 | [schema] logo: https://zerosumsolutions.com/apple-icon.png returns HTTP 200 with content-type image/png. | E41, E42 | supported (Sol supported; Jev 0.83) | [ ] |
| C39 | [schema] sameAs: the GitHub organization page at https://github.com/ZeroSum-Solutions lists Website: https://zerosumsolutions.com. | E43, E44 | supported (Sol supported; Jev 0.68) | [ ] |

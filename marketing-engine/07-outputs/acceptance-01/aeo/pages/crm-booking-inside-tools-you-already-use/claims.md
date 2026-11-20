# Claims for crm-booking-inside-tools-you-already-use

Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.

HUMAN step (ZAB-69, Meagan): check each row against its evidence entry, then replace `[ ]` with `[x] Meagan YYYY-MM-DD`. For the logo and sameAs rows the person also confirms that the image is the studio's logo and that the GitHub profile is the studio's. Nothing is published until every row is ticked. `engine aeo lint --require-tick` then passes.

| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | Zero Sum Solutions, a business systems studio in Los Angeles, does this for owner-led agencies and studios. | E1, E2 | not checked | [ ] |
| C2 | The work happens inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website. | E3 | not checked | [ ] |
| C3 | For a small agency it starts with three things. | E4 | not checked | [ ] |
| C4 | Form, email and LinkedIn enquiries land in one record, with an owner for each. | E5 | not checked | [ ] |
| C5 | A booking link for discovery calls writes each call to the same record. | E6 | not checked | [ ] |
| C6 | Each open proposal has a next step and a date, and its owner is reminded when it comes due. | E7 | not checked | [ ] |
| C7 | A free 30-minute call with Devin comes first. | E8 | not checked | [ ] |
| C8 | Next comes a read-only check: five hours on your own systems, with a live sample, a written go or no-go and a fixed quote. | E9 | not checked | [ ] |
| C9 | Before building, you and Devin agree the tests the workflow must pass. | E10 | not checked | [ ] |
| C10 | After the build you can approve the next milestone, keep it running with monthly support, or stop. | E11 | not checked | [ ] |
| C11 | The aim is a working first workflow within four weeks. | E12 | not checked | [ ] |
| C12 | Dates depend on access to your systems and are set in your quote. | E13 | not checked | [ ] |
| C13 | Every project gets a fixed quote before work starts. | E14 | not checked | [ ] |
| C14 | Hosting, model usage and software are billed at cost and disclosed before signing. | E15 | not checked | [ ] |
| C15 | No purchase is required for the first call. | E8 | not checked | [ ] |
| C16 | You approve each step before it starts. | E16 | not checked | [ ] |
| C17 | You do not have to change software. | E17 | not checked | [ ] |
| C18 | There is no new system for your team to learn first. | E18 | not checked | [ ] |
| C19 | If one of the tools will not allow outside access, the read-only check finds that out before any build starts. | E19 | not checked | [ ] |
| C20 | Read-only access comes first, and write access comes only for a build you approved. | E20 | not checked | [ ] |
| C21 | It is for owner-led agencies and studios. | E2 | not checked | [ ] |
| C22 | It is not for a business that wants to replace all its software at once. | E21 | not checked | [ ] |
| C23 | It is not for a business that wants a fixed price for the whole business before anyone has looked at it. | E21 | not checked | [ ] |
| C24 | Their new work reaches them by contact form, referral email and LinkedIn message, and each sits in a different inbox. | E22 | not checked | [ ] |
| C25 | The studio also works with jewelers, ceramics and craft studios, and gyms and fitness studios. | E23 | not checked | [ ] |
| C26 | Zero Sum is Devin Wiggins, one person accountable from the first call to the handover. | E24 | not checked | [ ] |
| C27 | Devin scopes, builds and tests each project. | E25 | not checked | [ ] |
| C28 | AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships. | E26 | not checked | [ ] |
| C29 | You talk to Devin, who does the work. | E27 | not checked | [ ] |
| C30 | There are two exits. | E28 | not checked | [ ] |
| C31 | If your software blocks access during the check, the work stops there and you get the reason in writing. | E29 | not checked | [ ] |
| C32 | If the build fails the tests you agreed, Devin has 10 business days to fix it; if it still fails, that milestone's fee is refunded. | E30 | not checked | [ ] |
| C33 | [schema] name: the studio's own structured data names it Zero Sum Solutions, also called Zero Sum. | E31 | supported (Sol supported; Jev 0.59) | [ ] |
| C34 | [schema] description: Zero Sum is a business systems studio in Los Angeles that fixes the costliest workflow in an established business first, inside the software the business already pays for. | E1 | supported (Sol supported; Jev 0.88) | [ ] |
| C35 | [schema] address: the studio's own structured data lists Los Angeles, region CA. | E32 | supported (Sol supported; Jev 0.86) | [ ] |
| C36 | [schema] founder: the studio's own page data names Devin Wiggins as its founder. | E33, E24 | supported (Sol supported; Jev 0.82) | [ ] |
| C37 | [schema] areaServed: the studio works in person across Southern California and remotely everywhere else. | E34 | supported (Sol supported; Jev 0.80) | [ ] |
| C38 | [schema] areaServed: the studio's own structured data names the United States as an area served. | E35 | supported (Sol supported; Jev 0.57) | [ ] |
| C39 | [schema] offer: Zero Sum offers a website audit that says what holds the site back, in the order to fix it. | E36 | supported (Sol supported; Jev 0.68) | [ ] |
| C40 | [schema] logo: https://zerosumsolutions.com/apple-icon.png returns HTTP 200 with content-type image/png. | E37, E38 | supported (Sol supported; Jev 0.83) | [ ] |
| C41 | [schema] sameAs: the GitHub organization page at https://github.com/ZeroSum-Solutions lists Website: https://zerosumsolutions.com. | E39, E40 | supported (Sol supported; Jev 0.68) | [ ] |

# Claims for crm-booking-inside-tools-you-already-use

Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.

HUMAN step (ZAB-69, Meagan): check each row against its evidence entry, then replace `[ ]` with `[x] Meagan YYYY-MM-DD`. For the logo and sameAs rows the person also confirms that the image is the studio's logo and that the GitHub profile is the studio's. Nothing is published until every row is ticked. `engine aeo lint --require-tick` then passes.

| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | Zero Sum Solutions, a business systems studio in Los Angeles, sets up one intake for enquiries, a discovery-call booking link and proposal reminders. | E1, E2, E41 | supported (Sol supported; Jev 0.84) | [ ] |
| C2 | It works inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website. | E3 | supported (Sol supported; Jev 0.98) | [ ] |
| C3 | Form, email and LinkedIn enquiries land in one record, with an owner for each. | E4 | supported (Sol supported; Jev 0.94) | [ ] |
| C4 | A booking link for discovery calls writes each call to the same record. | E5 | supported (Sol supported; Jev 0.74) | [ ] |
| C5 | Each open proposal has a next step and a date, and its owner is reminded when it comes due. | E6 | supported (Sol supported; Jev 0.85) | [ ] |
| C6 | You do not have to change software, and there is no new system for your team to learn first. | E7, E8 | supported (Sol supported; Jev 0.91) | [ ] |
| C7 | There are five steps, and access is checked before any promise. | E9 | supported (Sol supported; Jev 0.62) | [ ] |
| C8 | Zero Sum looks before it touches. | E10 | supported (Sol supported; Jev 0.98) | [ ] |
| C9 | Read-only access comes first, and write access comes only for a build you approved. | E11 | supported (Sol supported; Jev 0.96) | [ ] |
| C10 | You approve each milestone before it starts. | E12 | supported (Sol supported; Jev 0.99) | [ ] |
| C11 | The proposal says what Zero Sum can see. | E13 | supported (Sol supported; Jev 0.95) | [ ] |
| C12 | You start with a free 30-minute call with Devin. | E14 | supported (Sol supported; Jev 0.97) | [ ] |
| C13 | A read-only check follows: five hours on your own systems, with a live sample, a written go or no-go and a fixed quote. | E15, E16 | supported (Sol supported; Jev 0.78) | [ ] |
| C14 | Next comes the build, after you and Devin agree the tests the workflow must pass. | E17, E18 | supported (Sol supported; Jev 0.73) | [ ] |
| C15 | Then comes acceptance, with 30 days of defect correction afterwards. | E19, E20 | supported (Sol supported; Jev 0.76) | [ ] |
| C16 | You then approve the next milestone, keep it running with monthly support, or stop. | E21, E22 | supported (Sol supported; Jev 0.57) | [ ] |
| C17 | You spend 30 minutes on the first call, then give read-only access, agree the tests the workflow must pass, and approve each milestone. | E14, E23, E18, E12 | supported (Sol supported; Jev 0.75) | [ ] |
| C18 | The aim is a working first workflow within four weeks. | E24 | supported (Sol supported; Jev 0.91) | [ ] |
| C19 | Dates depend on access to your systems and are set in your quote. | E25 | supported (Sol supported; Jev 0.95) | [ ] |
| C20 | Every project gets a fixed quote before work starts. | E26 | supported (Sol supported; Jev 0.92) | [ ] |
| C21 | The read-only check is paid at signing and counts toward the fee. | E27, E28 | supported (Sol supported; Jev 0.86) | [ ] |
| C22 | Half the fee is due before the build and the other half when the tests pass. | E29 | supported (Sol supported; Jev 0.95) | [ ] |
| C23 | Hosting, model usage and software are billed at cost and disclosed before signing. | E30 | supported (Sol supported; Jev 0.97) | [ ] |
| C24 | Every proposal states who owns the work and how you export it, before you sign. | E31 | supported (Sol supported; Jev 0.97) | [ ] |
| C25 | It is for owner-led agencies and studios. | E32 | supported (Sol supported; Jev 0.68) | [ ] |
| C26 | It is not for a business that wants to replace all its software at once. | E33 | supported (Sol supported; Jev 0.94) | [ ] |
| C27 | It is not for a business that wants a fixed price for the whole business before anyone has looked at it. | E33 | supported (Sol supported; Jev 0.98) | [ ] |
| C28 | Zero Sum is Devin Wiggins, one person accountable from the first call to the handover. | E34 | supported (Sol supported; Jev 0.64) | [ ] |
| C29 | Devin scopes, builds and tests each project. | E35 | supported (Sol supported; Jev 0.98) | [ ] |
| C30 | AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships. | E36 | supported (Sol supported; Jev 0.96) | [ ] |
| C31 | AI talks to your customers only where you decide it should. | E37 | supported (Sol supported; Jev 0.96) | [ ] |
| C32 | A reply can wait as a draft until someone on your team approves it. | E37 | supported (Sol supported; Jev 0.99) | [ ] |
| C33 | There are two exits. | E38 | supported (Sol supported; Jev 0.97) | [ ] |
| C34 | If your software blocks access during the check, the work stops there and you get the reason in writing. | E39 | supported (Sol supported; Jev 0.94) | [ ] |
| C35 | If the build fails the tests you agreed, Devin has 10 business days to fix it; if it still fails, that milestone's fee is refunded. | E40 | supported (Sol supported; Jev 0.97) | [ ] |
| C36 | [schema] name: the studio's own structured data names it Zero Sum Solutions, also called Zero Sum. | E41 | supported (Sol supported; Jev 0.59) | [ ] |
| C37 | [schema] description: Zero Sum is a business systems studio in Los Angeles that fixes the costliest workflow in an established business first, inside the software the business already pays for. | E1 | supported (Sol supported; Jev 0.88) | [ ] |
| C38 | [schema] address: the studio's own structured data lists Los Angeles, region CA. | E42 | supported (Sol supported; Jev 0.86) | [ ] |
| C39 | [schema] founder: the studio's own page data names Devin Wiggins as its founder. | E43, E34 | supported (Sol supported; Jev 0.82) | [ ] |
| C40 | [schema] areaServed: the studio works in person across Southern California and remotely everywhere else. | E44 | supported (Sol supported; Jev 0.80) | [ ] |
| C41 | [schema] areaServed: the studio's own structured data names the United States as an area served. | E45 | supported (Sol supported; Jev 0.57) | [ ] |
| C42 | [schema] offer: Zero Sum offers a website audit that says what holds the site back, in the order to fix it. | E46 | supported (Sol supported; Jev 0.68) | [ ] |
| C43 | [schema] logo: https://zerosumsolutions.com/apple-icon.png returns HTTP 200 with content-type image/png. | E47, E48 | supported (Sol supported; Jev 0.83) | [ ] |
| C44 | [schema] sameAs: the GitHub organization page at https://github.com/ZeroSum-Solutions lists Website: https://zerosumsolutions.com. | E49, E50 | supported (Sol supported; Jev 0.68) | [ ] |

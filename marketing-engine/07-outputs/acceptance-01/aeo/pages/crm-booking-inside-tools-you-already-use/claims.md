# Claims for crm-booking-inside-tools-you-already-use

Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.

HUMAN step (ZAB-69, Meagan): check each row against its evidence entry, then replace `[ ]` with `[x] Meagan YYYY-MM-DD`. For the logo and sameAs rows the person also confirms that the image is the studio's logo and that the GitHub profile is the studio's. Nothing is published until every row is ticked. `engine aeo lint --require-tick` then passes.

| id | claim | evidence | agent check | person tick |
|---|---|---|---|---|
| C1 | Zero Sum Solutions, a business systems studio in Los Angeles, fixes the costliest workflow in an established business inside the software the business already pays for. | E1, E2 | supported (Sol supported; Jev 0.90) | [ ] |
| C2 | Its page for small agencies starts with one intake for enquiries, a discovery-call booking link and proposal reminders. | E3, E4 | supported (Sol supported; Jev 0.82) | [ ] |
| C3 | The work happens inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website. | E5 | supported (Sol supported; Jev 0.94) | [ ] |
| C4 | Its list of who it works with names jewelers, ceramics and craft studios, gyms and fitness studios and small agencies. | E6 | supported (Sol supported; Jev 0.84) | [ ] |
| C5 | Zero Sum is Devin Wiggins, one person accountable from the first call to the handover. | E7 | supported (Sol supported; Jev 0.64) | [ ] |
| C6 | For a small agency it starts with three things. | E3, E4 | supported (Sol supported; Jev 0.81) | [ ] |
| C7 | Form, email and LinkedIn enquiries land in one record, with an owner for each. | E8 | supported (Sol supported; Jev 0.94) | [ ] |
| C8 | A booking link for discovery calls writes each call to the same record. | E9 | supported (Sol supported; Jev 0.74) | [ ] |
| C9 | Each open proposal has a next step and a date, and its owner is reminded when it comes due. | E10 | supported (Sol supported; Jev 0.85) | [ ] |
| C10 | The aim is a working first workflow within four weeks. | E11 | supported (Sol supported; Jev 0.91) | [ ] |
| C11 | Dates depend on access to your systems and are set in your quote. | E12 | supported (Sol supported; Jev 0.95) | [ ] |
| C12 | You do not have to change software. | E13 | supported (Sol supported; Jev 0.87) | [ ] |
| C13 | The work happens inside the tools you already pay for. | E14 | supported (Sol supported; Jev 0.97) | [ ] |
| C14 | If one of them will not allow outside access, the read-only check finds that out before any build starts. | E15 | supported (Sol supported; Jev 0.91) | [ ] |
| C15 | Read-only access comes first, and write access comes only for a build you approved. | E16 | supported (Sol supported; Jev 0.96) | [ ] |
| C16 | Zero Sum says there is no new system for your team to learn first. | E17 | supported (Sol supported; Jev 0.90) | [ ] |
| C17 | One way to start is a free 30-minute call with Devin. | E18, E19 | supported (Sol supported; Jev 0.63) | [ ] |
| C18 | No purchase is required. | E20 | supported (Sol supported; Jev 0.96) | [ ] |
| C19 | You leave with a suggested first step, or a plain answer that it is not a fit. | E21, E22 | supported (Sol supported; Jev 0.81) | [ ] |
| C20 | Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote. | E23 | supported (Sol supported; Jev 0.85) | [ ] |
| C21 | You approve each step before it starts. | E24 | supported (Sol supported; Jev 0.97) | [ ] |
| C22 | Before building, you and Devin agree the tests the workflow must pass. | E25 | supported (Sol supported; Jev 0.93) | [ ] |
| C23 | AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships. | E26 | supported (Sol supported; Jev 0.96) | [ ] |
| C24 | [schema] name: the studio's own structured data names it Zero Sum Solutions, also called Zero Sum. | E2 | supported (Sol supported; Jev 0.59) | [ ] |
| C25 | [schema] description: Zero Sum is a business systems studio in Los Angeles that fixes the costliest workflow in an established business first, inside the software the business already pays for. | E1 | supported (Sol supported; Jev 0.88) | [ ] |
| C26 | [schema] address: the studio's own structured data lists Los Angeles, region CA. | E27 | supported (Sol supported; Jev 0.86) | [ ] |
| C27 | [schema] founder: the studio's own page data names Devin Wiggins as its founder. | E28, E7 | supported (Sol supported; Jev 0.82) | [ ] |
| C28 | [schema] areaServed: the studio works in person across Southern California and remotely everywhere else. | E29 | supported (Sol supported; Jev 0.80) | [ ] |
| C29 | [schema] areaServed: the studio's own structured data names the United States as an area served. | E30 | supported (Sol supported; Jev 0.57) | [ ] |
| C30 | [schema] offer: Zero Sum offers a website audit that says what holds the site back, in the order to fix it. | E31 | supported (Sol supported; Jev 0.68) | [ ] |
| C31 | [schema] logo: https://zerosumsolutions.com/apple-icon.png returns HTTP 200 with content-type image/png. | E32, E33 | supported (Sol supported; Jev 0.83) | [ ] |
| C32 | [schema] sameAs: the GitHub organization page at https://github.com/ZeroSum-Solutions lists Website: https://zerosumsolutions.com. | E34, E35 | supported (Sol supported; Jev 0.68) | [ ] |

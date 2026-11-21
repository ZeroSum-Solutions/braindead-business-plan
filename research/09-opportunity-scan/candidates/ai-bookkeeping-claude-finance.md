# Candidate: AI bookkeeping and money-clarity setup (Claude Personal Finance angle)

Source: Video 2 at 03:00-04:00. The host says Perplexity and ChatGPT had a finance feature earlier. Claude's post: https://claude.com/resources/articles/introducing-personal-finance-in-claude (copy: `.../sources/video2-evidence/claude-personal-finance.md`, dated 2026-11-05).
Date checked: 2026-11-19.
Category: mostly NOT a product for us. A small setup-and-support add-on at best.

## What it is
Personal Finance in Claude (beta, Pro, Max and Ultra plans, US). A person connects bank and card accounts through Plaid. Access is read-only. Claude sees bank name, account name, type, last four digits, balances, credit limits and up to two years of transactions. It answers "Where did my money go?", flags double charges and creeping bills, and builds charts and dashboards. It cannot move money and is "not designed to give investment advice". Chats in the hub are not used for training. Anthropic says it is "exploring" working with licensed professionals and regulated firms.

## License and repo health
No repo. Hosted Anthropic feature, personal-account only. The post names no business accounts, no QuickBooks, no bookkeeping workflow. (The summary of the video mentions a QuickBooks connector; I did not verify one in the Anthropic post.)

## What it does for an SMB
For a solo operator it can answer personal and mixed-account money questions. It does not do double-entry books, invoices, sales tax or payroll. Mixed personal and business spend is common for solo operators, so it helps them see cash, but it is no bookkeeper.

## How Zero Sum could sell it
Anthropic gives the feature away to Pro and Max users, so a product built on it has no price power. Realistic options:
1. A one-hour "set up Claude to read your money" session. A setup-and-support service, no finance advice.
2. Skip it. Bookkeeping and tax advice are regulated or high-liability work; the BRIEF's solo-operator target is better served by the site, AEO and care products.
I recommend option 2, with a note that clients may ask about it.

## Price model (guesses)
- Option 1: $150 for a 1-hour guided setup, $0 monthly. Our cost: 1 founder hour = $200 at the floor, so it loses money unless bundled.
- Any ongoing bookkeeping: not recommended; the market is full of $200-$500 per month human bookkeepers and software (guess, not researched).

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 2 | Anthropic ships it free inside the paid plan; the buyer can do it alone in minutes (Anthropic post, "connect one account, and ask a single question"). |
| Demand | 3 | People want money answers (host: "people have to use this"), but demand is for the feature, not for a service around it. |
| Build cost | 4 | Nothing to build; a guide takes a few hours. |
| Run cost | 4 | Near $0, but support questions about errors in numbers could be endless. |
| Time to first $ | 3 | Quick to offer, but weak to sell (guess). |
| ZS fit | 1 | Not our core: no site, no AEO, no agent product. |
| Moat | 1 | None. |
| Risk | 1 | Financial data, wrong-number liability, possible regulated advice, and Anthropic's own "Claude can make mistakes" warning. Beta and US-only. |
Total 19 of 40.

## Quick test
Do not test with real accounts. Read the Help Center article (https://support.claude.com/en/articles/18185620-use-personal-finance-with-claude) and check whether business accounts are allowed. No spend, no contact.

## Risks
- Liability for wrong financial answers.
- Handling client bank data (we must never see it).
- Possible unlicensed advice if we interpret numbers for clients.
- Anthropic may add features that make a setup service pointless.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: AI bookkeeping with Claude finance (rank 28 of 41, skip)
- Scores: S 2, D 3, B 4, R 5, T 3, F 1, M 1, K 1. Weighted 26.5 of 52.5 (50 of 100).
- Setup: $150 session. Monthly: none. Our cost: 1 h ($200 at floor).
- Changes: review: R 4->5 (one-off)

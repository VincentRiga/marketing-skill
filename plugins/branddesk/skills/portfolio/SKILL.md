---
name: portfolio
description: Brand and IP portfolio strategy for a holding, a founder or a company with several products. Maps who owns and uses each name, logo, domain, code base and content asset, finds ownership gaps, compares branded house, house of brands, endorsed and hybrid architectures, and sets registration priorities and intra-group agreements. Files only; never files, transfers or signs anything. Use when the user runs /branddesk:portfolio or asks how to organise, own, protect or name several brands or products.
argument-hint: "[group or company] [brand, brand, ...] [--jurisdictions ...] [--budget ...]"
---

# /branddesk:portfolio

Reply in the user's language. Read, under `${CLAUDE_PLUGIN_ROOT}/references/legal/`: `portfolio-and-watch.md` (sections 1 to 3), `risk-and-strategy.md`, `law-notes.md`, `case-file.md`, and the "Brand clearance" section of `../guardrails.md`.

## Steps

1. **Inventory.** Collect entities, brands, logos, slogans, domains, store listings, social handles, code and content from the project, the registers and the user. For each: who uses it, who owns it, what proves it. **Don't assume one owner.** An unknown owner stays unknown.
2. **Check the state of each sign.** Reuse existing clearance cases. Without one, run a `--quick` first filter and say that it isn't a clearance.
3. **Ownership gaps.** Compare filer, user, contracts, domain holder, store seller and code authors. List what would block an investment, an incorporation or a sale.
4. **Architecture.** Launch `branddesk:portfolio-architect`, and `branddesk:brand-strategist` for audiences and reputation. Compare the status quo with at least two alternatives.
5. **Priorities.** P1, P2, P3, NONE or INDETERMINATE for each sign, with trigger, owner, countries and classes. Fees only if looked up now.
6. **Challenge.** Launch `branddesk:independent-reviewer` on the recommendation. Audit the ownership statements with `branddesk:evidence-auditor`.
7. **Write** `.marketing/legal/portfolio.json` and `.marketing/legal/portfolio.md`. Run `privacy` on the folder.
8. **Report:** ownership gaps first, then architecture and why, the rejected alternative, priorities, agreements to prepare, what is unknown, and questions for the lawyer and the accountant.

Never transfer assets, sign or send agreements, file, or change store and domain accounts.

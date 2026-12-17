# Brand Desk

A Claude Code plugin that takes the way you sell today and turns it into a revenue machine. It reads your project and plans, researches competitors, works out your real costs, proposes honest, behavior-backed changes in an approval-gated plan, and then executes it through Stripe, Shopify or code edits.

## Commands

| Command | What it does | Changes anything? |
|---|---|---|
| `/branddesk:start` | Guided run of every step below, pausing after each | Only through apply |
| `/branddesk:auto` | The Brand Desk agent team: scan → propose → debate → plan → (after approval) execute | After approval only |
| `/branddesk:audit` | Scans the project and maps every sales touchpoint against the principles | No |
| `/branddesk:competitors` | Finds competitors and analyzes their pricing, with sources | No |
| `/branddesk:costs` | Cost wizard → price floor | No |
| `/branddesk:pricing` | Proposes optimal, competitive prices and plan architecture, with the math | No |
| `/branddesk:plan` | Writes `.marketing/MARKETING_PLAN.md`, one approvable line per action | No |
| `/branddesk:apply` | Executes approved lines: test mode first, per-action confirmation for live money, rollback log | Yes |
| `/branddesk:copy <text>` | Rewrites a piece of copy in 2–3 honest variants | Only if you pick one |
| `/branddesk:measure` | Before/after per action → keep, iterate or roll back | No |
| `/branddesk:brand` | Agency-style brand analysis: positioning, personas, voice, proof bank, offer map, content pillars, IG account diagnosis | No |
| `/branddesk:social` | Strategy for selling through posts: funnel mix, pillars, cadence, conversion paths, and a content plan | No |
| `/branddesk:post <idea or topic>` | Production-ready IG scripts (reel, carousel, single image, stories) with caption, hook variants, shot list, QA review | No (files only, never publishes) |
| `/branddesk:branding [url]` | Visual branding audit of the website: logo, colours, fonts, contrast, consistency, selling hierarchy; extracts design tokens | No |
| `/branddesk:brandcreate <what>` | Creates on-brand graphics on request (posts, carousels, stories, covers, ads, banners, OG images) as files with editable sources | Files only; asks before paid image generation |
| `/branddesk:uxaudit [url]` | Studio-grade UI/UX conversion audit: 10 lenses, mobile and desktop screenshots, located fixes, AI-slop check | No |
| `/branddesk:redesign <page>` | High-end, no-AI-slop redesign: art direction, then mockups for approval, then implementation on a branch with visual QA | Code on a branch, after approval; never deploys |
| `/branddesk:clearance <name> [logo]` | Brand intelligence and conflict check for names, logos, domains and company names: protectability, seven search levels, opposing and defence counsel, evidence audit, risk scores by country, reasoned opinion. Also answers trade mark questions without a case | Files only |
| `/branddesk:rebrand [name\|logo\|full]` | Keep or change? Then brand DNA, 40–60 names, funnel, separate name and logo clearance, migration plan with rollback | Files only; you choose at each step |
| `/branddesk:portfolio [brands]` | Who owns what, brand architecture, registration priorities and intra-group agreements for several brands | Files only |
| `/branddesk:watch <brand>` | Dated snapshot compared with the last one: new filings, names, domains, apps, deadlines. Runs on request, it isn't active monitoring | Files only |
| `/branddesk:help` | This list | No |

Typical flows:
- Sales and pricing: `/branddesk:auto`, or `audit → competitors → costs → pricing → plan → apply → measure`.
- Social: `brand → social → post`.
- Design and conversion: `branding → uxaudit → plan → redesign → measure`.
- Brand protection: `clearance → rebrand` (only if justified) `→ branding → apply`, then `watch`. Several brands: `portfolio`.
- Visual: `branding → brandcreate` (e.g. turn a `/branddesk:post` carousel script into finished slides).

## Principles

Eleven principle cards in four families. Rule: max one per family on the same touchpoint.

- **Copy:** framing, affordability illusion, loss aversion
- **Price architecture:** anchoring, contrast, rule of 3, decoy, paradox of choice
- **Offer:** power of free, endowment
- **Urgency:** scarcity

Add your own in `references/principles/` (see the README there).

## The /branddesk:auto team

| Agent | Default model | Role |
|---|---|---|
| scout | haiku | Repo scan, touchpoints, price history |
| market-researcher | sonnet | Competitor pricing from the web |
| finance-analyst | sonnet | Unit economics and price floor |
| pricing-strategist | sonnet | Price architecture proposals |
| copy-strategist | sonnet | Copy and offer proposals |
| skeptic | sonnet | Challenges every proposal |
| compliance | sonnet | Guardrails, veto power |
| ux-researcher | sonnet | UI/UX conversion audit (when there is a site) |
| design-director | opus | Art direction, design proposals, AI-slop veto |
| head-of-marketing | opus | Final decision, writes the plan |

Social team (used by `/branddesk:brand` and `/branddesk:post`):

| Agent | Default model | Role |
|---|---|---|
| brand-strategist | sonnet | Brand analysis from evidence |
| scriptwriter | sonnet | Writes and revises post scripts |
| creative-director | opus | Craft and strategy review, demands revisions |
| compliance | sonnet | Disclosure, testimonials, claims, originality |

Brand protection team (used by `/branddesk:clearance`, `/branddesk:rebrand`, `/branddesk:portfolio` and `/branddesk:watch`). The main thread is lead counsel and Chief Strategy Officer, because subagents can't start other subagents:

| Agent | Default model | Role |
|---|---|---|
| trademark-researcher | sonnet | Trade mark investigator: registers and real-world use, with sources and gaps |
| law-researcher | sonnet | Opens official law and case law, checks version and dates |
| linguistic-analyst | sonnet | Meaning, sound and associations in each language |
| visual-analyst | sonnet | Logo comparison and originality |
| opposing-counsel | sonnet | Argues the case against you |
| defense-counsel | sonnet | Answers it point by point |
| independent-reviewer | opus | Judges both sides and the scores |
| evidence-auditor | sonnet | Checks that each source supports its sentence |
| red-team-reviewer | opus | Attacks the final opinion |
| ip-counsel | opus | Rules on each conflict, writes the opinion |
| naming-strategist | sonnet | Generates and filters new names |
| portfolio-architect | opus | Ownership map and brand architecture |
| brand-strategist | sonnet | Brand DNA |

Models are sized to the task, not all set to the biggest one. Change `model:` in `agents/*.md` to tune cost and quality.

## Brand intelligence: modes, checks and limits

`/branddesk:clearance` accepts `--quick`, `--standard` (default) and `--deep`, plus `--adversarial`, `--international` and `--pre-filing`. Other flags: `--jurisdictions`, `--goods-services`, `--classes`, `--logo`, `--company`, `--first-use`, `--target-market`, `--expansion-market`, `--deadline`, `--case-file`, `--budget`. The 0.5.0 form, `<name> [logo] [countries] [sector]`, still works.

`scripts/brandintel.py` does what shouldn't depend on a model: spelling and sound metrics, query variants, logo hashes, case file validation, citation checks, snapshot comparison, privacy check. It was tested on Python 3.14; it uses only the standard library and should run on 3.9 or later, which is untested. Pillow is optional, for logos. Without Python the commands still work and say which checks didn't run.

- **Legal knowledge base:** `references/legal/kb/`. Coverage is uneven and declared: the EU and Italy have the main provisions read; the US, UK, DE, FR, ES, CH, BR and AU are partial; CN, CA, JP, KR, IN and AE are pointers to official sources only. See `references/legal/law-map.md`.
- **Scores are ordered judgments, not probabilities.** Without evidence they are INDETERMINATE.
- **Registers may block automated access.** The plugin logs a gap and gives you the query; it never bypasses a CAPTCHA.
- **Not included:** OCR, image embeddings, automatic Vienna codes, phonetics beyond it, en, es, fr and de, and background monitoring.
- **Tests:** `benchmarks/`, with what was run and what wasn't.

## Safety by design

- Nothing changes before you approve the plan, line by line.
- Stripe: test mode first. Every live-money action is confirmed individually, prices are never deleted (new price + archive old one), existing subscribers are grandfathered by default.
- No fake scarcity, fake reference prices, fake reviews or hidden renewals. See `references/guardrails.md` (EU Omnibus / UCPD and others). This is not legal advice.
- Social: scripts are files. Nothing is published, scheduled, boosted or replied to without your explicit request. Claims only from the brand's proof bank; disclosure, consent and originality are checked.
- Brand clearance is an AI analysis, not a lawyer's opinion. It never files, pays, registers domains or contacts anyone, and it never declares a name "free".
- Every write is logged to `.marketing/log.md` with rollback steps.

## Connectors

Works with whatever is connected and degrades gracefully: Stripe (MCP or CLI), Shopify, other billing or commerce tools, analytics, web search. Without connectors, it prints the exact manual steps.

## Data

Everything the plugin learns lives in `.marketing/` in your project (profile, costs, competitors, plan, log, results). Costs are never sent to external services. Legal cases live in `.marketing/legal/cases/`: keep them out of git. A `.gitignore` entry doesn't protect files already tracked, backups or synced folders, so run `brandintel.py privacy <folder>`.

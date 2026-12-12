# marketing

A Claude Code plugin that takes the way you sell today and turns it into a revenue machine. It reads your project and plans, researches competitors, works out your real costs, proposes honest, behavior-backed changes in an approval-gated plan, and then executes it through Stripe, Shopify or code edits.

## Commands

| Command | What it does | Changes anything? |
|---|---|---|
| `/marketing:start` | Guided run of every step below, pausing after each | Only through apply |
| `/marketing:auto` | Multi-agent marketing team: scan → propose → debate → plan → (after approval) execute | After approval only |
| `/marketing:audit` | Scans the project and maps every sales touchpoint against the principles | No |
| `/marketing:competitors` | Finds competitors and analyzes their pricing, with sources | No |
| `/marketing:costs` | Cost wizard → price floor | No |
| `/marketing:pricing` | Proposes optimal, competitive prices and plan architecture, with the math | No |
| `/marketing:plan` | Writes `.marketing/MARKETING_PLAN.md`, one approvable line per action | No |
| `/marketing:apply` | Executes approved lines: test mode first, per-action confirmation for live money, rollback log | Yes |
| `/marketing:copy <text>` | Rewrites a piece of copy in 2–3 honest variants | Only if you pick one |
| `/marketing:measure` | Before/after per action → keep, iterate or roll back | No |
| `/marketing:brand` | Agency-style brand analysis: positioning, personas, voice, proof bank, offer map, content pillars, IG account diagnosis | No |
| `/marketing:social` | Strategy for selling through posts: funnel mix, pillars, cadence, conversion paths, and a content plan | No |
| `/marketing:post <idea or topic>` | Production-ready IG scripts (reel, carousel, single image, stories) with caption, hook variants, shot list, QA review | No (files only, never publishes) |
| `/marketing:branding [url]` | Visual branding audit of the website: logo, colours, fonts, contrast, consistency, selling hierarchy; extracts design tokens | No |
| `/marketing:brandcreate <what>` | Creates on-brand graphics on request (posts, carousels, stories, covers, ads, banners, OG images) as files with editable sources | Files only; asks before paid image generation |
| `/marketing:uxaudit [url]` | Studio-grade UI/UX conversion audit: 10 lenses, mobile and desktop screenshots, located fixes, AI-slop check | No |
| `/marketing:redesign <page>` | High-end, no-AI-slop redesign: art direction, then mockups for approval, then implementation on a branch with visual QA | Code on a branch, after approval; never deploys |
| `/marketing:help` | This list | No |

Typical flows:
- Sales and pricing: `/marketing:auto`, or `audit → competitors → costs → pricing → plan → apply → measure`.
- Social: `brand → social → post`.
- Design and conversion: `branding → uxaudit → plan → redesign → measure`.
- Visual: `branding → brandcreate` (e.g. turn a `/marketing:post` carousel script into finished slides).

## Principles

Eleven principle cards in four families. Rule: max one per family on the same touchpoint.

- **Copy:** framing, affordability illusion, loss aversion
- **Price architecture:** anchoring, contrast, rule of 3, decoy, paradox of choice
- **Offer:** power of free, endowment
- **Urgency:** scarcity

Add your own in `references/principles/` (see the README there).

## The /marketing:auto team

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

Social team (used by `/marketing:brand` and `/marketing:post`):

| Agent | Default model | Role |
|---|---|---|
| brand-strategist | sonnet | Brand analysis from evidence |
| scriptwriter | sonnet | Writes and revises post scripts |
| creative-director | opus | Craft and strategy review, demands revisions |
| compliance | sonnet | Disclosure, testimonials, claims, originality |

Models are sized to the task, not all set to the biggest one. Change `model:` in `agents/*.md` to tune cost and quality.

## Safety by design

- Nothing changes before you approve the plan, line by line.
- Stripe: test mode first. Every live-money action is confirmed individually, prices are never deleted (new price + archive old one), existing subscribers are grandfathered by default.
- No fake scarcity, fake reference prices, fake reviews or hidden renewals. See `references/guardrails.md` (EU Omnibus / UCPD and others). This is not legal advice.
- Social: scripts are files. Nothing is published, scheduled, boosted or replied to without your explicit request. Claims only from the brand's proof bank; disclosure, consent and originality are checked.
- Every write is logged to `.marketing/log.md` with rollback steps.

## Connectors

Works with whatever is connected and degrades gracefully: Stripe (MCP or CLI), Shopify, other billing or commerce tools, analytics, web search. Without connectors, it prints the exact manual steps.

## Data

Everything the plugin learns lives in `.marketing/` in your project (profile, costs, competitors, plan, log, results). Costs are never sent to external services.

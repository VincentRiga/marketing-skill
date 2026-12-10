---
name: costs
description: Guided wizard that works out a business's real costs (variable per unit, payment fees, fixed monthly, volume, target margin), first by reading what it can from the project and providers, then asking only the questions that fit the business type. Saves .marketing/costs.json for pricing. Use when the user runs /marketing:costs or asks what their minimum price should be.
argument-hint: "[--reset]"
---

# /marketing:costs

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/pricing-math.md` (sections 1–2).

## Steps

1. **Understand first, ask second.** Read `.marketing/profile.md` (create it via the audit discovery step if missing). Pre-fill everything you can:
   - Stripe/Shopify: real prices, order volume, average order value, refunds, payment fees actually charged (balance transactions), churn.
   - Code and config: hosting provider, third-party APIs with per-call costs (AI models, SMS, maps, email), infrastructure files.
   - Mark each pre-filled value with its `source`.
2. **Pick the question set for the business type**, then ask only what's still missing. Use a structured question tool if available (multiple choice with ranges plus "other"), otherwise ask in prose. Max ~4 questions per step, and explain in one line why each matters.
   - **SaaS / app:** compute/AI cost per active user, third-party per-seat costs, support hours per customer, hosting, team cost, tools, expected users, churn.
   - **E-commerce / physical goods:** unit COGS, packaging, shipping and fulfilment, returns rate, marketplace fees, storage, ad spend per order.
   - **Services / courses / info products:** delivery hours per client, hourly value of the user's time, platform fees, materials, cohort size.
   - **Hospitality / rentals:** cleaning and linen per stay, OTA commissions, utilities, tourist tax, fixed property costs, occupancy.
   - **Always:** target margin, markets and currency, whether displayed prices include VAT, current monthly volume (or an estimate, labelled as one).
3. **Payment fees:** read them from the provider if possible. Otherwise look up the processor's current public pricing for the user's region, cite the URL, and confirm with the user. Never use remembered numbers.
4. **Save `.marketing/costs.json`**, every field as `{ "value": ..., "unit": "...", "source": "user|stripe|shopify|code|estimate" }`.
5. **Show the floor** using `pricing-math.md` section 2: break-even price and price at target margin, with the formula and inputs. Flag the cost lines that weigh most and say whether they look high.
6. **Next step:** `/marketing:pricing`.

Costs are sensitive business data. Keep them in `.marketing/` only, and never send them to web searches or external services.

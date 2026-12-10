# Affordability illusion (temporal price partitioning)
Family: copy

**Definition.** Expressing a large price as a small recurring unit makes it feel manageable.

**Why it works.** People compare the small unit to small everyday spends (a coffee, a bus ticket) instead of to their budget.

**Signals**
- A monthly or annual price that is high for the audience, shown only as a total.
- B2C products priced above an everyday-spend level *(heuristic: > ~30/month)*.
- An annual plan shown only as a yearly total.

**Before / After**
- "€348/year" → "€29/month, billed yearly" → "less than €1 a day".
- "€1,200 course" → "4 payments of €300" (only if instalments actually exist).

**Implement.** Add the per-day, per-week or per-use figure next to the real price. Instalments: Stripe subscription schedules or a payment-plan provider; Shopify instalment apps.

**Don't use when.** B2B buyers with procurement (they want the annual total). The per-day figure isn't meaningfully smaller.

**Guardrail.** The real total and the billing frequency stay visible and unambiguous. Never show only the daily figure. Round the per-day figure so the claim stays true ("less than €1/day" must be true).

**Measure.** Pricing page → checkout rate; share of annual vs monthly plans.

**Conflicts.** framing on the same price string (one rewrite per string).

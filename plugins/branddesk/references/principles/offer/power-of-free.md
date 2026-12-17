# Power of free (zero-price effect)
Family: offer

**Definition.** "Free" is valued disproportionately, more than an equivalent discount.

**Why it works.** A zero price removes the perceived downside, so the choice feels risk-free and emotionally positive.

**Signals**
- First-order or signup incentives are small percentage or currency discounts.
- Shipping is a separate visible fee.
- Low-cost add-ons are sold that could be bundled.

**Before / After**
- "8% off sneakers" → "Free cleaning kit with every pair" (the kit costs you €3).
- "10% off annual" → "2 months free with annual".
- "Shipping €4.90" → "Free shipping over €40".

**Implement.** Shopify: automatic discount with a free gift line item, or a free-shipping threshold. Stripe: coupon for free months, `trial_period_days`, or a free add-on line item.

**Don't use when.** The free item costs you more than the discount it replaces (check unit cost in `.marketing/costs.json`). Buyers don't value the gift.

**Guardrail.** "Free" must really be free. If the cost is folded into the main price, don't also advertise that price as reduced. Conditions (minimum spend, while stocks last) must be clear before checkout.

**Measure.** First-order conversion, average order value, gift cost per acquired customer.

**Conflicts.** endowment, when both use a gift on the same offer (pick one story).

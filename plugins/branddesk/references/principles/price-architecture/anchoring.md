# Anchoring bias
Family: price-architecture

**Definition.** The first number people see becomes the reference point for judging every number after it.

**Why it works.** People adjust from the anchor, and adjust too little, even when they know it's arbitrary.

**Signals**
- Discounts shown only as the final price, with no reference price.
- The cheapest option is the first thing visitors see.
- Annual plans shown without the monthly equivalent they replace.
- Sales calls or quotes that open with the lowest number.

**Before / After**
- "Now €84" → "~~€120~~ €84, save 30%" (only if €120 is a lawful reference price, see Guardrail).
- Pricing table ordered cheapest → priciest → ordered priciest → cheapest (or highlight the top plan first on mobile).
- "Annual: €290" → "Monthly would be €348. Annual: €290".

**Implement.** Strike-through reference prices, plan order, "value stack" lists (component values adding up to more than the price), the first number in quotes and sales scripts. Stripe has no native "compare-at" price: keep the reference price in your own data or in price metadata. Shopify: `compareAtPrice` on the variant.

**Don't use when.** No honest reference exists. The audience is price-savvy and will check (B2B procurement, comparison shoppers) and you have nothing to back it.

**Guardrail.** Hard rule: the reference price must be real. In the EU, any announced price reduction must show as the "prior price" the lowest price applied in at least the previous 30 days (Price Indication Directive 98/6/EC, Art. 6a, added by the Omnibus Directive 2019/2161). Elsewhere, fictitious "was" prices are typically deceptive pricing. Before recommending a strike-through, check price history (Stripe price objects, Shopify history, git history of the pricing page) and record the evidence in the plan.

**Measure.** Conversion on the discounted item, average selling price, plan mix.

**Conflicts.** contrast and decoy on the same price set (they all set a reference; choose one).

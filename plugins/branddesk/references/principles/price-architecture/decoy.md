# Decoy effect (asymmetric dominance)
Family: price-architecture

**Definition.** Adding an option that is priced close to your target but clearly worse makes the target look like a steal. The decoy isn't meant to sell.

**Why it works.** The target beats the decoy on every dimension for a small price difference, so choosing it feels obviously smart. Without the decoy, buyers compare only the cheap option and the target, and pick the cheap one.

**Signals**
- Two options with a large price gap, and nearly everyone picks the cheaper one.
- A high-margin product you want to push sits next to a much cheaper one.
- Upgrade rates from the entry tier are low.

**Before / After**
- Starter €9 / Team €39 → most pick Starter. Add Plus €34 (1 seat, 5 projects) next to Team €39 (5 seats, unlimited projects) → Team becomes the obvious deal.
- Gym: off-peak €25 / full access €45 → add "full access, no classes" €42 → full access sells more.

**Implement**
1. First decide the **target**: the option with the best margin or LTV, using `.marketing/costs.json`.
2. Design the decoy: price within *(heuristic)* 85–95% of the target, and clearly inferior on the attributes buyers care about.
3. Place it directly next to the target, same visual weight, no badge.
4. Stripe: create the decoy's product and price. Pricing page: insert it, badge the target.

**Don't use when.** You can't make the decoy clearly inferior. The decoy would be the profitable choice for buyers who actually need it (then it isn't a decoy, it's a tier).

**Guardrail.** The decoy must be a real product that can be bought and delivered as described. Showing an option you refuse to sell is deceptive.

**Measure.** Share choosing the target, ARPU. The decoy's own sales should stay low; if they don't, re-price it.

**Conflicts.** rule-of-3, anchoring, contrast on the same set.

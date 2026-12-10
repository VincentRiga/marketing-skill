---
name: pricing
description: Propose new competitive but optimal prices and a price architecture (tiers, decoy or rule-of-3, anchors, annual vs monthly, per-day framing), combining the cost floor, the competitor band and the price-architecture principle cards. Shows all the math. Use when the user runs /marketing:pricing or asks what to charge or how to structure plans.
argument-hint: "[product or plan to push]"
---

# /marketing:pricing

Reply in the user's language. Read:
- `${CLAUDE_PLUGIN_ROOT}/references/pricing-math.md`
- `${CLAUDE_PLUGIN_ROOT}/references/principles/price-architecture/` (all cards)
- `${CLAUDE_PLUGIN_ROOT}/references/principles/copy/affordability.md`
- `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md`

## Steps

1. **Inputs.** You need `.marketing/profile.md`, `.marketing/costs.json` and `.marketing/competitors.md`. If one is missing, tell the user and run the missing command first (`/marketing:costs` or `/marketing:competitors`), or continue with an explicitly labelled assumption if the user prefers.
2. **Target.** Ask which product/plan the user most wants to sell. If the argument names it, use that. Otherwise propose the one with the best margin × volume and confirm.
3. **Floor and band.** Compute the floor (with and without target margin) and the market band. If the floor is above the market's p75, stop and flag the business-model problem before proposing prices.
4. **Positioning.** Recommend penetration, parity or premium, with a reason grounded in the profile (differentiation, proof, brand, stage).
5. **Architecture.** Choose **one** of rule-of-3 or decoy for the plan set (decoy when the target is the top option, rule-of-3 when it is the middle one), plus at most one anchor device and one display device (affordability). Check margins on every tier, including the decoy.
6. **Write `.marketing/pricing.md`** with a table per tier: proposed price, floor, band position, margin at expected volume, principle used, what's included, assumptions. Show a visual ❌ current → ✅ proposed layout of the pricing page.
7. **Existing customers.** State explicitly that existing subscribers stay on their current price (grandfathered) unless the user decides otherwise.
8. **Next step:** `/marketing:plan`, which turns this into approvable actions. This command does not change any price.

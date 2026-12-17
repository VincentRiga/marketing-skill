# Pricing math

Show every formula and input in the proposal, so the user can check it. Never hardcode payment-processor fees or tax rates from memory: read them from the user's provider, look them up on the provider's current pricing page, or ask.

## 1. Unit economics (from `.marketing/costs.json`)
- `variable_cost_per_unit`: COGS, shipping, packaging, compute/API cost per user or per order, per-seat third-party licences.
- `payment_fee_pct` and `payment_fee_fixed`: from the processor's current pricing for the user's region and card mix.
- `fixed_costs_monthly`: hosting, tools, salaries, rent, marketing retainers.
- `expected_units_monthly`: realistic volume (from current data, or the user's estimate, labelled as an estimate).
- `target_margin_pct`: contribution margin the user wants.
- `tax_inclusive`: whether displayed prices include VAT/sales tax (B2C EU: yes).

## 2. Price floor
```
fixed_per_unit   = fixed_costs_monthly / expected_units_monthly
cost_per_unit    = variable_cost_per_unit + fixed_per_unit
gross_factor     = tax_inclusive ? (1 + vat_rate) : 1        # the % fee is charged on the gross amount
net_price_needed = (cost_per_unit + payment_fee_fixed) / (1 - payment_fee_pct * gross_factor - target_margin_pct)
display_floor    = net_price_needed * gross_factor
```
Here `target_margin_pct` is margin on the net (ex-tax) price.
Below `display_floor` the product loses money at that volume. Also report the floor at 0% margin (break-even).

For subscriptions, also compute:
- `LTV = ARPU * gross_margin_pct / monthly_churn` (only with real churn data; otherwise mark it as an assumption).
- Healthy rule of thumb *(heuristic)*: LTV/CAC ≥ 3 and CAC payback ≤ 12 months.

## 3. Market band (from `.marketing/competitors.md`)
Normalize every competitor price before comparing:
- same period (monthly), same unit (per seat / per order / per kg), same currency (state the FX date), same tax treatment;
- annual plans → monthly equivalent;
- note what's included (features, limits, support), so the comparison is like-for-like.

Report `min`, `p25`, `median`, `p75`, `max` for each comparable tier.

## 4. Positioning
| Position | When | Target price |
|---|---|---|
| Penetration | New entrant, low differentiation, network effects | p25 to median, never below the floor |
| Parity | Comparable product, compete on experience | around the median |
| Premium | Clear differentiation, strong brand or proof | p75 to max, justified by the value stack |

Price = max(display_floor, chosen band point), then adjust to a psychological price point (e.g. 29 rather than 30, or round premium numbers such as 300 for luxury).

If the floor sits above the market's p75, flag it as a **business-model problem** (costs too high, or wrong segment), not a pricing problem.

## 5. Architecture
Once the target price is set, pick the architecture with the principle cards: rule-of-3 or decoy for the plan set, anchoring for the reference, affordability for display. Check the margin of every tier, including the decoy.

## 6. Output
Each proposed price comes with its floor, band position, margin at expected volume, the principle behind its placement, and the assumptions it depends on.

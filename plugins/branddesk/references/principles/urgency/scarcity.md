# Scarcity
Family: urgency

**Definition.** People want something more when they believe it is running out.

**Why it works.** Scarcity signals demand and value, and triggers fear of missing out. Classic study: identical cookies were rated more desirable from a nearly empty jar (Worchel, Lee & Adewole, 1975).

**Signals**
- Real limits exist (stock, seats, cohort size, launch window) but aren't shown.
- Buyers delay: long time-to-purchase, many return visits before checkout.

**Before / After**
- Product page with no stock info → "4 left in stock" (when inventory really is 4).
- Course page → "Cohort of 30, 9 seats left, enrolment closes 1 March".
- Launch → "Launch price until Sunday 23:59, then €49".

**Implement**
- Physical goods: read REAL inventory (e.g. Shopify inventory levels) and show it only below a threshold *(heuristic: ≤ 10 units or ≤ 5% of normal stock)*, rendered from live data, never hardcoded.
- Digital goods (unlimited supply): no quantity scarcity. Use genuine time or capacity limits: a coupon with a real end date (Stripe `redeem_by`), capped seats, a limited edition.

**Don't use when.** Supply isn't actually limited. It would run permanently (it stops being believed). Another urgency device is already on the page.

**Guardrail.** Hard rule: never invent stock counts, viewer counts or deadlines. Countdown timers must not reset per visitor or per session. In the EU, falsely stating that a product is available only for a very limited time is blacklisted in all circumstances (Unfair Commercial Practices Directive 2005/29/EC, Annex I, point 7). Regulators elsewhere (e.g. the US FTC) also act on fake urgency.

**Measure.** Conversion on the scarce item, time-to-purchase, and refund or complaint rate (to catch backlash).

**Conflicts.** loss-aversion on the same element; any second urgency device on the same page.

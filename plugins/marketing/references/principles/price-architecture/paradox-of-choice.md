# Paradox of choice (choice overload)
Family: price-architecture

**Definition.** Too many options overwhelm buyers and push them toward doing nothing.

**Why it works.** More options make comparison harder and raise the fear of choosing wrong, so people postpone. The size of the effect varies a lot between studies: it's strongest when options are hard to compare and buyers lack clear preferences. Test it, don't assume it.

**Signals**
- Catalogue or plan pages with many similar options and no guidance.
- High page views but low add-to-cart; long time on page.
- More than ~4 plans *(heuristic)*, or feature tables with dozens of rows.

**Before / After**
- A shop homepage listing 60 teas → "New here? Start with these 5" (full catalogue one click away).
- 6 plans → 3 plans + "Enterprise: talk to us".
- Long feature matrix → 3–5 differentiating rows, the rest collapsed.

**Implement.** Curated collections (Shopify collection "Best sellers" built from real sales), a "Help me choose" quiz, fewer visible plans (archive extras in Stripe, but keep existing subscribers on them), collapsed comparison tables.

**Don't use when.** Buyers are experts who want the full range (spare parts, B2B catalogues). Then improve filters instead.

**Guardrail.** "Best sellers" and "Most popular" must come from real sales data.

**Measure.** Add-to-cart or plan-selection rate, time to decision, bounce rate.

**Conflicts.** rule-of-3 or decoy if they push the option count back up.

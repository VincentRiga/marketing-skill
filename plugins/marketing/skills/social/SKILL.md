---
name: social
description: Build the strategy for selling through Instagram posts, covering the funnel mix, pillars × funnel grid, which principle cards to apply in posts, offer and tracking per convert post, a sustainable cadence, and a first content plan of post ideas. Writes .marketing/social/strategy.md. Use when the user runs /marketing:social or asks how to sell their brand with posts.
argument-hint: "[weeks of plan, default 4]"
---

# /marketing:social

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/social/social-strategy.md`, `${CLAUDE_PLUGIN_ROOT}/references/social/hooks.md`, `${CLAUDE_PLUGIN_ROOT}/references/social/platform-specs.md` and `${CLAUDE_PLUGIN_ROOT}/references/principles/README.md`.

## Steps

1. **Require the brand.** If `.marketing/brand.md` is missing, say so and run `/marketing:brand` first. Social strategy without a brand analysis is guesswork.
2. **Platform specs.** Refresh `.marketing/social/platform-specs.md` as `platform-specs.md` describes.
3. **Diagnose.** From `brand.md` §9 (or the analytics connector): the current funnel mix, what works, and what is missing to turn attention into sales. Check that the offer map has tracked destinations; if not, propose them (UTM convention, codes, DM keywords).
4. **Strategy.** Write `.marketing/social/strategy.md`:
   - objective and the 1–2 KPIs that prove social sells (not likes);
   - funnel mix with reasons, adjusted from the starting heuristic by the diagnosis;
   - pillars × funnel grid;
   - which principle cards fit this brand's posts, and which are off-limits for it (e.g. no scarcity if nothing is really limited);
   - cadence the user can sustain with their declared resources, and timing from the account's data or a test plan;
   - conversion path for each offer: post → destination → tracking;
   - learning loop: when and how results are reviewed.
5. **Content plan.** For the requested number of weeks (default 4), list post ideas in a table: date slot, format, pillar, stage, hook (one line), offer/CTA, principle. Ideas only, not full scripts.
6. **Report** the strategy in brief and the plan table. Offer to script any idea with `/marketing:post <idea ID>`.

This command never schedules or publishes anything.

# Redesign playbook

Used by `/marketing:redesign` and by `/marketing:apply` for plan actions in the **design** family. The goal is the highest visual sellability that can be measured, not "prettier".

## 1. Inputs
`ux-audit.md` (findings and redesign candidates), `branding.md` (tokens), `brand.md` (positioning, voice, proof bank), `audit.md` and principle cards (offer and price presentation), approved plan lines. Missing `ux-audit.md` → run `/marketing:uxaudit` first, or at least on the target page.

## 2. Direction (needs approval before any code)
Write `.marketing/design/direction.md`:
- **Goal per page:** the single action, the leak it fixes (U-IDs), the metric.
- **Art direction:** point of view, reference world, what changes vs what stays (brand equity), type and colour decisions mapped to tokens. If the tokens themselves need to change, propose that separately.
- **Wireframe per page:** a section order with the job of each section (e.g. 1 outcome + product visual + CTA, 2 proof, 3 how it works, 4 offer/price, 5 objections FAQ, 6 final CTA). Mobile order first.
- **Copy:** final headlines and CTAs (work with `/marketing:copy` rules; claims from the proof bank only).
- **Assets:** needed photos/graphics; create with `/marketing:brandcreate` or list shots to take.
- **2 directions maximum** when the choice is open: a safe one (fix the leaks inside the current identity) and a bold one (new art direction). Each gets a rendered mockup, e.g. a static HTML page screenshotted at mobile and desktop, saved to `.marketing/design/mockups/`.

Show the mockups. The user picks one, or asks for changes, before implementation.

## 3. Implementation (code)
- **Preflight.** Check git status; work on a new branch (`marketing/redesign-<page>`); never commit or deploy unless asked.
- **Use what's there.** Follow the project's stack and component system. Use design tokens or CSS variables instead of hard-coded values, and extend the existing tokens rather than forking them.
- **Pricing pages.** Change price presentation only (layout, hierarchy, toggles). Price values change through `/marketing:pricing` and `apply`, keeping code and provider in lockstep.
- **Keep it fast.** Don't regress performance: optimised images with explicit sizes, `font-display` and font subsetting, no blocking scripts, no layout shift on the CTA.
- **Accessibility.** Contrast AA, focus states, labels, alt text, reduced motion.
- **Real states.** Implement hover, focus, loading, empty and error states.

## 4. Visual QA loop (max 3 rounds)
1. Run the site locally (or a preview) and screenshot each changed page at 390 px and 1440 px.
2. **Self-check.** Run the `anti-slop.md` self-check and the 10 lenses from `ux-audit.md`.
3. **Review.** With subagents, send the before/after screenshots and `direction.md` to `marketing:design-director` for a verdict (ship / revise with exact fixes). Add `marketing:compliance` when claims, prices, urgency or consent UI changed.
4. **Fix and repeat** until "ship" or 3 rounds; report any remaining dissent.

## 5. Ship and measure
- Before/after screenshots side by side in `.marketing/design/<page>/`.
- Log in `.marketing/log.md`: branch, files, U-IDs addressed, rollback (revert the branch or commit).
- Suggest an A/B test when there's enough traffic (the tool if connected; otherwise a split by URL or a feature flag). Otherwise do a before/after comparison with `/marketing:measure`, using matched windows.
- Never deploy to production, publish or push without an explicit request.

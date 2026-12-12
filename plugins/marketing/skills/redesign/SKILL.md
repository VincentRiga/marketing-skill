---
name: redesign
description: High-end, no-slop redesign of pages to maximize visual sellability. Writes an art direction and wireframes from the UX audit, brand and tokens, then renders mockups for approval. After approval it implements the chosen design in the project's code on a branch, with a visual QA loop reviewed by the design director, before/after screenshots and an A/B or measurement plan. Never deploys or publishes. Only runs when the user invokes /marketing:redesign.
argument-hint: "<page or U-IDs> [--direction safe|bold] [--mockup-only]"
disable-model-invocation: true
---

# /marketing:redesign

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/design/redesign-playbook.md`, `${CLAUDE_PLUGIN_ROOT}/references/design/anti-slop.md`, `${CLAUDE_PLUGIN_ROOT}/references/design/ux-audit.md` and `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md` (the "Design and UX" and "Execution safety" sections).

## Steps

1. **Context.** Read `.marketing/ux-audit.md`, `branding.md`, `brand.md`, `audit.md` and `MARKETING_PLAN.md` (any approved design lines).
   - If `ux-audit.md` is missing, run the `/marketing:uxaudit` steps on the target page first.
   - If `branding.md` is missing, extract the tokens with the `/marketing:branding` steps.
2. **Direction.** Write `.marketing/design/direction.md` as the playbook describes. Have `marketing:design-director` challenge it (point of view, slop risk, selling logic), then revise.
3. **Mockups.** Render a mockup for each direction, mobile and desktop, into `.marketing/design/mockups/`. Use static HTML/CSS with the real tokens and real copy, screenshotted.
   - For images, use the user's real assets, or `/marketing:brandcreate`, or placeholders marked as "shot to take".
   - Show the mockups and ask the user to pick or change one. **Stop here if `--mockup-only` was given, or if the user doesn't approve a direction.**
4. **Implement** on a new branch, following the playbook's rules for stack, tokens, performance, accessibility and states.
   - Price values never change here: if needed, point to `/marketing:pricing` and `/marketing:apply`.
5. **Visual QA loop.** At most 3 rounds of screenshots → self-check → `marketing:design-director` verdict → fix. Add `marketing:compliance` when claims, prices, urgency or consent UI changed.
6. **Deliver.**
   - Before/after screenshots and the changed files.
   - The log entry in `.marketing/log.md`, with branch and rollback.
   - The U-IDs addressed.
   - An A/B or measurement plan, and the date to run `/marketing:measure`.
   - Ask before committing. Never push, deploy or publish unless the user explicitly asks.

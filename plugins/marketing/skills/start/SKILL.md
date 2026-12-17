---
name: start
description: Guided end-to-end run of the marketing skill, step by step with the user. Covers audit, competitors, costs wizard, pricing, plan, approval, apply and measure scheduling, pausing after each step. Use when the user runs /marketing:start or asks to "make this sell better" without naming a step. For the hands-off multi-agent version use /marketing:auto.
argument-hint: "[focus area, optional]"
---

# /marketing:start

Reply in the user's language. This is the interactive pipeline: you run each step yourself and pause for the user between steps.

1. **Audit.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/audit/SKILL.md`. Pause: show the top findings, ask whether to continue to pricing or go straight to the plan.
1b. **UX audit.** If the project has a website or app UI, offer to run `${CLAUDE_PLUGIN_ROOT}/skills/uxaudit/SKILL.md`. Run `branding` first if there are no design tokens. Pause and show the score and the biggest leak.
1c. **Brand conflicts.** If the brand is new, about to expand abroad, or has never been checked, offer `/marketing:clearance`. A running legal deadline comes before every other step.
2. **Competitors.** Skip if the user doesn't want pricing changes. Follow `${CLAUDE_PLUGIN_ROOT}/skills/competitors/SKILL.md`.
3. **Costs wizard.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/costs/SKILL.md`.
4. **Pricing.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pricing/SKILL.md`.
5. **Plan.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/plan/SKILL.md`, and collect approvals.
6. **Apply.** Never execute from this command. When lines are approved, tell the user to run `/marketing:apply`, which runs only on explicit invocation. For approved **design** lines, or for a page that needs a full rebuild, point to `/marketing:redesign <page>`.
7. **Measure.** Tell the user when to run `/marketing:measure` (typically after 2–4 weeks, or once each action has enough traffic). Offer to schedule a reminder if the client supports scheduled tasks.

If `.marketing/` already has results from earlier runs, show what exists and offer to resume from the first incomplete step instead of starting over.

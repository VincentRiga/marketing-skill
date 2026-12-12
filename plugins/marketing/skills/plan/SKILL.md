---
name: plan
description: Turn audit, pricing and competitor findings into an approval-gated marketing plan (MARKETING_PLAN.md), with one action per line, before/after examples, the principle used, honesty evidence, risk, impact/effort, metric and rollback. Use when the user runs /marketing:plan or asks for a plan to sell more.
argument-hint: "[focus, e.g. pricing page, onboarding, emails]"
---

# /marketing:plan

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/plan-template.md`, `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md` and `${CLAUDE_PLUGIN_ROOT}/references/principles/README.md`.

## Steps

1. Read `.marketing/audit.md` (run `/marketing:audit` first if missing), plus `pricing.md`, `competitors.md`, `ux-audit.md` and `branding.md` if present.
2. Draft actions from the findings.
   - UX findings (U-IDs) become actions in the **design** family. Group related findings per page, use the UX lens in place of a principle card, and follow `${CLAUDE_PLUGIN_ROOT}/references/design/anti-slop.md`.
   - A page flagged for redesign becomes a single action, run through `/marketing:redesign`.
   - For every other action, open the relevant principle card and follow its Implement, Don't-use-when and Guardrail sections.
3. **Check every action:**
   - at most one principle per family on the same touchpoint;
   - every claim is backed by evidence you can cite (price history, real stock, real sales);
   - no guardrail is broken; ideas that would break one go to "Rejected ideas" with the reason;
   - each action has a metric and a rollback.
4. Order by impact ÷ effort. Put urgent guardrail fixes first, regardless of score.
5. Write `.marketing/MARKETING_PLAN.md` from the template. Each action gets its own `[ ] approved` box.
6. Present the plan in chat as a compact table (ID, action, principle, impact, risk), then ask the user which lines to approve. They can tick boxes in the file, or answer "A1, A3", "all", or "all except A4".
7. Record the approvals in the file. Then point to `/marketing:apply`.

Never execute anything from this command.

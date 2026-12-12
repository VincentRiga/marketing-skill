---
name: apply
description: Execute the approved lines of .marketing/MARKETING_PLAN.md, editing code and copy and acting on connected providers (Stripe, Shopify), test mode first, with per-action confirmation for anything touching live money, and a rollback log. Only runs when the user invokes /marketing:apply.
argument-hint: "[action IDs, e.g. A1 A3]"
disable-model-invocation: true
---

# /marketing:apply

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md` (the "Execution safety" section is binding) and `${CLAUDE_PLUGIN_ROOT}/references/connectors.md`.

## Steps

1. Read `.marketing/MARKETING_PLAN.md`. Run only lines marked approved, restricted to the IDs in the argument if given. If nothing is approved, stop and point to `/marketing:plan`.
2. **Preflight.** Detect connectors. For Stripe, determine and state **test or live mode**. For code edits, check the git status and suggest a branch (don't commit unless asked).
3. **Group each action's changes** so that code and provider changes ship together. Example: a new Stripe price and the pricing page that shows it go together, or neither does.
4. **For each action:**
   1. Show exactly what will change: files with diffs; provider objects with fields and values.
   2. Test mode or code-only → proceed after the plan approval.
   3. Live mode, or anything that changes what real customers are charged → ask for confirmation of **this specific action**, even though the plan line is approved.
   4. Execute. Stripe prices are immutable: create the new price, then archive the old one. Never delete. Never migrate existing subscribers unless that is a separate approved line.
   5. Verify by reading back the object or file.
   6. Append to `.marketing/log.md`: date, action ID, provider, object type and ID, before → after, rollback steps.
4b. **Design-family actions** follow `${CLAUDE_PLUGIN_ROOT}/references/design/redesign-playbook.md`: direction and mockup approved first, work on a branch, a visual QA loop with screenshots, and never deploy.
5. **No connector for a step** → print exact manual instructions (dashboard clicks or CLI commands) and mark the step "manual, pending" in the log.
6. **On error:** stop that action, roll back its partial changes if it is safe to do so, log what happened, and continue only with independent actions.
7. **Finish** with a summary: done, pending manual, skipped, plus the date to run `/marketing:measure`, and update the plan file's status.

Never move money, issue refunds, email customers, or publish ads or social posts from this command unless the user explicitly asked for that exact action.

---
name: rebrand
description: Rebrand pipeline for a new name and/or logo. Decides whether to keep or change and how deep to go, defines the brand DNA, generates 40 to 60 names in different families, narrows them through language, conflict and strategy filters without forcing a shortlist, clears the logo separately, and writes a migration plan with continuity and rollback (SEO, domains, stores, APIs, OAuth, email, customers). Produces files only; never files, buys or publishes. Use when the user runs /branddesk:rebrand or asks for a new brand name or logo after a conflict.
argument-hint: "[name|logo|full] [current brand] [--case-file path] [--budget amount]"
---

# /branddesk:rebrand

Reply in the user's language. Read, under `${CLAUDE_PLUGIN_ROOT}/references/`: `legal/options-and-rebrand.md`, `legal/risk-and-strategy.md`, `legal/clearance-method.md`, `legal/law-map.md`, `design/anti-slop.md`, `branding/creative-production.md`, and the "Brand clearance" section of `guardrails.md`.

## Steps

1. **Retain or rebrand?** Read the latest case file or `.marketing/legal/clearance-*.md`. If there is none, run the `/branddesk:clearance` steps on the current sign first, unless the reason isn't legal.
   - Always test "keep the name and strengthen it" as a real alternative.
   - Compare `keep_cost` with `change_cost`, with ranges, inputs and the input that flips the result. Missing data stays missing.
   - If a smaller step solves the problem, recommend that instead.
   - State the recommended depth, then **get the user's go-ahead**.
2. **Brand DNA.** Launch `branddesk:brand-strategist` in rebrand mode, or do it yourself: what survives, what can change, what must go.
3. **Names** (skip for logo-only). Launch `branddesk:naming-strategist`, then `branddesk:linguistic-analyst` on the survivors. Save everything, with the reasons for each rejection, to `.marketing/legal/naming.md`.
4. **Clear the finalists.** Full clearance, with the adversarial rounds, on at most five. High or critical risk is out. An undetermined one stays provisional, with its gaps listed. Warn the user before an unreleased name goes into a third-party tool.
5. **Present what survived,** from three down to none, recommend one and explain why. If none survives, say so and go back to step 3. **The user chooses.**
6. **Logo.** Up to 3 directions on the chosen name, rendered with the `/branddesk:brandcreate` rules (state the cost before any paid generation), reviewed by `branddesk:design-director`. Then a **separate clearance** for the figurative part with `branddesk:visual-analyst`, and the authorship file. The user chooses.
7. **Migration plan.** Write `.marketing/legal/rebrand-plan.md` with every area of the reference, continuity, tests and rollback, and the filing plan by country and class with fees looked up now. Add the executable lines to `.marketing/MARKETING_PLAN.md` as unapproved actions.
8. **Report:** the new sign, the remaining risks, what the attorney must confirm **before the announcement**, and the next step (`/branddesk:branding` for new tokens, `/branddesk:watch` for a baseline, `/branddesk:apply` for approved lines).

Never announce, file, pay, register domains or change the live site from this command. Keep new names confidential until they've been filed.

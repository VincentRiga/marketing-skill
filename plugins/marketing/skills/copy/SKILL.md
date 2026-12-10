---
name: copy
description: Rewrite a piece of sales copy (headline, CTA, plan bullets, price line, email, ad) using the copy, offer and urgency principle cards, returning 2-3 honest variants with the principle behind each. Use when the user runs /marketing:copy or pastes copy and asks to make it sell better.
argument-hint: "<text, file path, or file:line>"
---

# /marketing:copy

Reply in the user's language, and write the variants in the language of the original copy.

1. Get the text from the argument (literal text, a file, or `file:line`). If there's no argument, ask for it.
2. Identify the element type (headline, CTA, price line, plan bullets, email subject, ad) and the buyer's moment (first visit, comparison, checkout, trial end, cancel).
3. Read the cards that fit from `${CLAUDE_PLUGIN_ROOT}/references/principles/` (copy, offer, urgency) and `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md`.
4. Produce 2–3 variants, each using a **different** principle:
   - ❌ original → ✅ variant
   - principle used, and one line on why it fits
   - any fact that needs checking for the claim to be true (e.g. "only if stock is really under 10")
5. Recommend the variant to A/B test first.
6. If the text came from a file, offer to apply the chosen variant. Edit only after the user picks one.

Never add claims you can't verify from the project (numbers, reviews, stock, deadlines).

# MARKETING_PLAN.md template

```markdown
# Marketing plan: <project>, <YYYY-MM-DD>

## Summary
<3 lines: the main problem in how it sells today, the biggest lever, expected effect.>

Markets: <countries>. Stripe mode: <test/live/none>. Connectors: <list>.

## Baseline
| Metric | Value | Source |
|---|---|---|
| Conversion (visit → purchase/signup) | | |
| ARPU / AOV | | |
| Plan mix | | |
| Trial → paid | | |

## Actions (ordered by impact ÷ effort)

### A1. <short title>  [ ] approved
- **Touchpoint:** <page / email / checkout / Stripe object>
- **Principle:** <card name> (family: <family>). For design actions: <UX lens> (family: design, findings: U1, U4)
- **Before → After:**
  - ❌ <current>
  - ✅ <proposed>
- **How:** <code edit in file:line | Stripe: create price X, archive Y | Shopify: ... | design: /marketing:redesign <page>, mockup path | manual step>
- **Evidence it's honest:** <data that backs every claim, e.g. price history, real stock>
- **Risk:** low/medium/high + why. Guardrail: <rule>
- **Impact / effort:** H/M/L, H/M/L
- **Measure:** <metric>, check on <date>
- **Rollback:** <how to undo>

### A2. ...

## Rejected ideas
<Ideas the team considered and dropped, with the reason (e.g. "fake countdown: illegal in EU").>

## Open questions for you
<Anything that blocks a line.>
```

Rules:
- At most one principle per family per touchpoint.
- Every line is independently approvable. Approving the plan as a whole still means each live-money action gets its own confirmation in `apply`.

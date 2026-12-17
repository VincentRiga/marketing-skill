# Endowment effect
Family: offer

**Definition.** Once people feel they own something, they value it more and resist giving it up.

**Why it works.** Ownership shifts the reference point: keeping the product becomes the baseline, so stopping feels like a loss.

**Signals**
- Pay-first onboarding with no trial or free tier.
- Trials that don't let users create or customize anything (no sense of ownership).
- No personalisation in copy ("your workspace", "your library").

**Before / After**
- "Subscribe: €19/month" → "Your workspace is ready. Use it free for 14 days."
- Showroom-only → "Try it at home for 30 days".

**Implement.** Stripe: `trial_period_days` on the subscription, with or without collecting a card. Onboarding that has the user create something in the first session. Possessive copy.

**Don't use when.** Each trial user costs a lot (compute, support, physical goods; check `.marketing/costs.json`). No "aha" moment is reachable inside the trial.

**Guardrail.** If a card is collected and the trial converts automatically, show the price, the first charge date and how to cancel before signup, and send a reminder before the first charge. Many jurisdictions and card networks require this.

**Measure.** Trial start rate, trial→paid conversion, activation inside the trial.

**Conflicts.** power-of-free, when both rely on a gift. loss-aversion pairs well at trial end, but on a different touchpoint.

# Risk scores and strategy

## 1. Scores
Every dimension gets a whole number from 0 to 100, or `INDETERMINATE`. **They are ordered judgments, not probabilities.** 60 doesn't mean "60% chance of losing".

| Band | Meaning for a risk |
|---|---|
| 0–39 | Remote on the evidence collected |
| 40–59 | Arguable |
| 60–74 | Serious |
| 75–100 | Severe: likely to stop the plan if it materialises |

**Risks:** `ABSOLUTE_REFUSAL_RISK` · `RELATIVE_REFUSAL_RISK` · `OPPOSITION_RISK` (someone with standing files one) · `INFRINGEMENT_RISK` · `ENFORCEABILITY_WEAKNESS` (how little the right would stop) · `UNFAIR_COMPETITION_RISK` · `COPYRIGHT_RISK` · `DESIGN_RIGHT_RISK` · `DOMAIN_DISPUTE_RISK` · `LITIGATION_EXPOSURE` (what a dispute would cost and disrupt) · `INTERNATIONAL_EXPANSION_RISK` · `COMMERCIAL_CONFUSION_RISK` (buyers mix them up, whatever the law says) · `REBRANDING_URGENCY`

**Reliability, reported apart:** `EVIDENCE_CONFIDENCE` · `SOURCE_QUALITY` · `SEARCH_COVERAGE` (higher is better) · `LEGAL_UNCERTAINTY` (higher is worse)

## 2. Rules, checked by `case validate`
1. A number needs at least one evidence ID. Otherwise `INDETERMINATE`, with what's missing.
2. Each score has: reason, evidence, assumptions, contrary elements, missing information, overrides.
3. **A conflict score under 40 needs `SEARCH_COVERAGE` of at least 50 and a completed search.** Without them, "low risk" is really "unknown".
4. A conflict score of 75 or more goes in `blocking_conflicts`. The recommendation must deal with it first.
5. **No total and no average.** Brand value, cost and enthusiasm never reduce a legal score. They belong in the strategy.
6. An override (double identity, reputation, real confusion, final judgment, bad faith) names the rule and the evidence.
7. Score the countries separately when they differ. `risk-assessment.json` holds the overall view; put the per-country matrix in the report.
8. The validator checks form and consistency. It can't tell whether the score is right: the independent reviewer does.

`SEARCH_COVERAGE` guide: 0–24 identity only; 25–49 some registers or levels missing in core countries; 50–74 all levels attempted, core registers answered, known gaps; 75+ second sources agree and the remaining gaps are minor.

## 3. Fifteen options
Compare every realistic one. Discard the others in one line each.

| # | Option | Fits when |
|---|---|---|
| 1 | Keep as it is | Low risk, or the gain from change is smaller than its cost |
| 2 | File | The sign passes protectability, owner and goods are settled |
| 3 | Register name and logo separately | Each one has value alone; be honest about a weak word |
| 4 | Change the logo | Figurative conflict, or a weak word that needs a stronger symbol |
| 5 | Change part of the name | The conflict sits in one element and the new part is distinctive |
| 6 | Limit territory | The conflict is in a country you can leave out |
| 7 | Limit goods or services | The overlap is in something you don't need |
| 8 | Coexistence agreement | Both can really live apart |
| 9 | Licence | The owner is willing, and dependence is acceptable |
| 10 | Acquire the earlier right | Small or inactive owner |
| 11 | Opposition | You hold the earlier right and the term is open |
| 12 | Revocation | Non-use or loss of distinctiveness, provable |
| 13 | Nullity | Earlier right, descriptiveness or bad faith at filing |
| 14 | Settlement | A dispute exists and the cost of fighting exceeds the gap |
| 15 | Full rebrand | Criteria in `options-and-rebrand.md` |

**Eleven criteria:** legal feasibility, residual risk, cost, time, revenue exposure, SEO, brand equity, customer retention, international scalability, reversibility, opportunity cost. Use words (strong, fair, poor, unknown) with a reason. Don't add them up.

Options combine. Say which come first, which are alternatives, and which close others.

## 4. Money and time
- Horizons: 3, 12, 36 and 60 months, **only where data exists**. Without revenue data, give the structure and ask for the inputs.
- Never invent costs, probabilities or revenue. Official fees: from the office's site, with URL and date. Professional fees: quotes, or a range labelled as an estimate with its source.
- Show formula, inputs and their origin (user, document, source, assumption).
- **Sensitivity:** say which input flips the recommendation, and at what value.
- Count opportunity cost: what the team would do with the same weeks.

**Keeping a legally weak mark can be the rational choice.** Conditions: no blocking conflict, the name sells because it's clear, the stronger protection is built elsewhere (symbol, house mark, domains, content, reputation), and the user accepts in writing that competitors can use similar words. State the trigger that would reopen the decision.

## 5. The decision
The main thread, as Chief Strategy Officer, writes:
1. What to do and the order.
2. Why, in legal and commercial terms.
3. The best rejected alternative and why it lost.
4. Risks that stay.
5. Assumptions that would change the answer, with a trigger for each.
6. Checks for the professional.

A commercial reason may outweigh a **weakness**. It never cancels a **blocking conflict**: that needs a legal solution, a limit, or an exit.

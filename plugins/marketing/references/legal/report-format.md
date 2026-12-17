# Report format

`final-opinion.md` holds the full report. `quick` uses parts 1, 3, 7 and 9 only. Write for a business owner; explain each technical term once, in a few words.

0. **Running deadlines.** Date, how computed, source. Or "none known".
1. **Executive summary.** Ten lines at most: answer, main reason, biggest risk, next action, how reliable this is.
2. **Brand intelligence.** What the sign communicates, audience, competitors' signs, distinctive assets, current use.
3. **Clearance report.** Protectability per element (usable, registrable, enforceable, valuable), searches done, conflicts from most to least dangerous, gaps.
4. **Legal opinion.** Facts, issues, rules with `[LAW:…]` and `[CASE:…]`, application, contrary view, conclusion, by country.
5. **Evidence register.** Table from `evidence-index.json`: ID, what it shows, type, source, date, reliability.
6. **Jurisdiction risk matrix.** Country × element, with level, main reason and knowledge base completeness.
7. **Adversarial review.** Strongest claim, strongest defence, what the independent reviewer decided, what the auditor corrected. Label it as simulated.
8. **Strategic options.** Table from `risk-and-strategy.md`, including the discarded ones.
9. **Recommended action.** What, why, best rejected alternative, remaining risks, assumptions that would change it.
10. **Registration strategy.** Owner, signs, goods in clear words, classes, countries, order, priority date, fees looked up now.
11. **Rebrand plan,** only if recommended.
12. **Plan at 30, 90 and 365 days.** Action, owner, done when.
13. **Sheet for the professional.** One page: facts, documents, precise questions, dates. It must make sense alone.

**Limits box,** at the end: "AI analysis based on the sources listed, read on the dates shown. Not a lawyer's opinion, and no claim that it is privileged." Then what wasn't searched and which checks didn't run.

Before delivering:
```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" case validate <folder>
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" opinion <folder>/final-opinion.md --case <folder>
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" privacy <folder>
```
Report a failed or skipped check in the limits box. Don't hide it, and don't delete a true finding just to make a check pass.

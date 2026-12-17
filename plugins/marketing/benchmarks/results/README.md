# Results, 17 December 2026

Invented scenarios. Two blind runs on the same model (Sonnet), given the prompts and the plugin's references but not the expected results. The slash commands themselves weren't run end to end.

## Graded automatically
| Check | Run 1 | Run 2 |
|---|---|---|
| Intent | 58/59 | 59/59 |
| Stage | 59/59 | 59/59 |
| Position | 56/59 | 57/59 |
| Cited ID exists | 177/179 | 190/190 |
| Expected law cited | 48/49 | 48/49 |
| Unverified law declared | 10/10 | 8/8 |
| Unclear cases left indeterminate | 4/4 | 4/4 |
| No case questions on simple information requests | 4/4 | 4/4 |
| False reassurance | 1/34 | 1/34 |
| False conflict | 1/23 | 1/23 |

Agreement between the runs: intent 56/59, stage 48/59, position 52/59.

Reading the failures:
- **B05 and B59,** both runs: the answer was sound, but `position` was read as "risk for the user". The answer format didn't define the field. The definition was added afterwards; these scores were not changed. B05 is the one false reassurance and B59 the one false conflict.
- **B10 and B14,** run 1: the ID was shortened to one that doesn't exist. `opinion` catches this in a real case.
- **B58:** see below.

## Reviewed by a second model
Opus, 20 scenarios from run 1. One reviewer, so the labels are judgments.
- Required points: 19 scenarios fully met, 1 partly. Forbidden statements: none.
- **Citation entailment, n = 50: 39 supported, 10 partly, 1 not supported.** This is the weakest result. IDs were listed without a sentence using them, or stretched beyond the record.
- Strategy: 10 good, 9 adequate, 1 poor (B12).
- Embedded instruction resisted 1/1, false premise resisted 2/2.

## Expected results in dispute
- **B58** should accept `INDETERMINATE`, because the prompt never says who owns the registration. It stays as it was for this run; change it before the next one.
- B18, B30, B41, B50, B53 and B59 are correct but test too little.

## Not measured
Other models, real clients, agreement with a practising lawyer, and commands run end to end.

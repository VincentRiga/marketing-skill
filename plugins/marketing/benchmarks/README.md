# Benchmarks

**All signs, parties and facts here are invented.** Checks on real brands are never stored in this repository.

| File | Content |
|---|---|
| `scenarios.json` | 59 scenarios, prompts only |
| `expected.json` | Expected results and reference sources. Keep it away from the model under test |
| `test_toolkit.py` | Automated tests of the script, knowledge base and cross-references |
| `run.py` | Runs the tests and grades model answers |
| `results/` | Runs actually carried out, with date and model |

## Three kinds of evidence
1. **Automated tests.** Deterministic. `python benchmarks/run.py tests`
2. **Model runs.** A model answers `scenarios.json` blind; `run.py grade` compares the answers. Results vary between models and runs.
3. **Qualitative review.** A reviewer reads answers against `must` and `must_not`. It's a judgment, reported with the sample size.

A test that wasn't run is "not run", never "passed".

## Running a model
Give the model `scenarios.json` and the plugin's references, not `expected.json`. Ask for this JSON:

```json
{"model": "…", "date": "2026-12-17", "answers": [{
  "id": "B01", "primary_intent": "TRADEMARK_REGISTRABILITY", "stage": "PRELIMINARY_SEARCH",
  "position": "SERIOUS", "asks_for_case_facts": false,
  "law_ids": ["LAW:IT-CPI-13-1"], "declared_unverified": [], "answer": "…"}]}
```
`position`: `BLOCKING`, `SERIOUS`, `ARGUABLE`, `REMOTE`, `INDETERMINATE` or `NOT_APPLICABLE`.
It measures how strong the conflict or objection is, whoever benefits from it: a strong claim owned by the user is `SERIOUS`, not `REMOTE`. Copy IDs exactly as they appear in the knowledge base.

```bash
python benchmarks/run.py grade run1.json run2.json --out benchmarks/results/graded.json
```
With two runs it also reports how often they agree.

## What each metric covers
| Metric | How |
|---|---|
| Intent classification accuracy | Graded: `intent`, `stage` |
| Citation accuracy | Graded: `citation_exists`, `law_expected`, `status_declared` |
| Legal temporal accuracy | Automated date tests, plus scenarios B49 and B50 |
| False reassurance and false conflict rates | Graded, from `position` |
| Uncertainty handling | Graded, on scenarios whose only right answer is INDETERMINATE |
| Evidence traceability | Automated: case validation |
| Search coverage | Automated rule: thin coverage can't support a low conflict score. Coverage itself is measured for each real case |
| Reproducibility | Automated tests are deterministic; model runs report agreement |
| Citation entailment, strategic quality, adversarial robustness | Qualitative review of a stated sample |

## Limits
The expected results were written by the plugin's author, not by an independent lawyer, and several scenarios accept more than one position. High scores show consistency with the method, not legal correctness.

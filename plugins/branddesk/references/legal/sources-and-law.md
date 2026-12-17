# Sources and law

How the plugin stores, checks and cites law. The data is in `kb/provisions.json`, `kb/cases.json` and `kb/jurisdictions.json`. `law-map.md` is generated from them, so read it for an overview and never edit it by hand.

## What each status allows
| Status | Meaning | In an opinion |
|---|---|---|
| `VERIFIED_CURRENT` | Text read at the official source on the recorded date | May carry a conclusion. Re-open it if it decides the outcome or was read over 180 days ago |
| `VERIFIED_HISTORICAL` | Text read, but in a reproduction or a version that may not be the latest | Re-open the official text first |
| `SECONDARY_SOURCE_ONLY` | Known through commentary | Say "secondary source". Can't carry a conclusion alone |
| `REQUIRES_VERIFICATION` | Known to exist, content not confirmed | Open it, or write "not verified" |
| `NOT_YET_EFFECTIVE` | Adopted, not in force on the date that matters | Only for planning. Give the date it starts |
| `SUPERSEDED` | No longer in force on that date | Only for facts of that period |
| `UNVERIFIED` | No source read | A lead, never an authority |

"Verified" means someone read the text. It doesn't mean the summary covers every condition, exception or judgment. Empty fields mean "not recorded", not "none".

## Rank the sources
1. Binding law: treaties, regulations, statutes, as consolidated on the date that matters.
2. Judgments, with the authority recorded in `authority_level`. A lower or foreign court is persuasive at most.
3. Decisions of offices and dispute panels.
4. Office guidelines.
5. Doctrine and commentary.
6. Law-firm articles.
7. Commercial advice.

Levels 5 to 7 help find a rule. They don't prove it. If two sources conflict, show both and explain which one you follow.

## Which date counts
Fix the date before reading the law: filing or priority date for earlier rights and bad faith, date of use for infringement, today for a new filing, the planned date for an expansion. Then run `kb get <ID> --on <date>`. If the law changed in between, look for the transitional rules and say if you couldn't read them.

## Citing
- In opinions write `[LAW:…]`, `[CASE:…]` and `[E-…]` for evidence. `brandintel.py opinion` checks that they exist and that weak statuses are declared next to the citation.
- Before citing, read the record's `summary` or `legal_principles` and check that it says what your sentence says. No stretching: "can block" isn't "will fail". Copy the ID exactly, and don't list an ID that no sentence uses.
- The checker can't tell whether a source really supports the sentence. The evidence auditor does that by reading both.
- For judgments: give the facts that match, the facts that differ, later developments, and why it applies. A principle without a factual comparison isn't an argument.
- Never cite a judgment from memory. If it isn't in the knowledge base, open it, then add a card or cite it with link and date.

## United States: pick the test before applying it
Registration disputes at the USPTO and TTAB use the *du Pont* list. Infringement courts use the list of their own circuit: the Ninth uses *Sleekcraft*, the Second *Polaroid*. Name the foreseeable forum first. If it's unknown, say so and show whether the answer changes.

## Coverage is uneven, and you must say so
`jurisdictions.json` declares one of:
- `CORE_READ`: main trade mark provisions read. National case law may still be thin.
- `PARTIAL`: some provisions read, listed gaps.
- `POINTER_ONLY`: only official links. No rule is recorded, on purpose.

For a `PARTIAL` or `POINTER_ONLY` country, `branddesk:law-researcher` reads the official source during the case. If it can't, the country stays INDETERMINATE and goes to local counsel.

## Adding or updating a record
1. Open the official source. Record URL, language, version date and today's date.
2. Summarise in your own words. Keep quotes minimal.
3. Fill only the fields you read. Never copy a status from another record.
4. Run `kb render`, then `kb check`.

In a case, put new findings in the case file under `legal-sources/` or `case-law/`. Change the plugin's knowledge base only when working on the plugin itself.

## Without Python
Read the JSON directly, compare the dates yourself, and write "automatic checks not run" in the report.

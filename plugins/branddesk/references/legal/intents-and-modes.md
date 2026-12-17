# Intents and modes

Classify the request **before any search**. The wrong intent wastes the user's time or, worse, gives a theory answer to someone with a deadline.

## Step 1: what stage is it?
| Stage | Signs | What to do |
|---|---|---|
| `THEORY` | "How does … work?", no sign of their own | Explain with sources. No intake, no search |
| `KNOWLEDGE_BASE` | Wants a method, dataset, workflow or prompt | Design it. **Don't ask for a name, a logo or facts of a case** |
| `PRELIMINARY_SEARCH` | A name idea, nothing launched | Clearance, light intake |
| `STRATEGY` | Existing brand, choices to make | Clearance plus options |
| `CONCRETE_CONFLICT` | A specific other party, no formal step | Full case, evidence first |
| `PENDING_DISPUTE` | Letter, opposition, lawsuit, office action, platform notice | **Deadline first**, then full case. Recommend a lawyer the same day |

A hypothetical ("suppose X opposes us") is strategy, not a pending dispute. If the user mentions any received document, treat it as pending until its date is known.

## Step 2: which intents?
Pick one primary and any secondary intents.

| Intent | Typical request | Main output |
|---|---|---|
| `LEGAL_INFORMATION` | What is genuine use? | Short sourced explanation |
| `LEGAL_OPINION` | Give me an opinion on this conflict | Opinion with citations |
| `LEGAL_RESEARCH` | Find the case law on weak elements | Research memo, cards |
| `LEGAL_KNOWLEDGE_ARCHITECTURE` | Design a legal database for brands | Data model, sources, update process |
| `LEGAL_WORKFLOW_DESIGN` | Build a clearance process for my team | Steps, roles, controls |
| `TRADEMARK_CLEARANCE` | Can I use this name? | Clearance report |
| `TRADEMARK_REGISTRABILITY` | Will this be registered? | Protectability analysis per element |
| `INFRINGEMENT_ANALYSIS` | Are they infringing, or are we? | Element-by-element analysis |
| `OPPOSITION_ANALYSIS` | Can they oppose? Can we? | Standing, grounds, dates, proof |
| `CEASE_AND_DESIST_RESPONSE` | We got a letter | Deadline, evidence to keep, brief for the lawyer |
| `TRADEMARK_ENFORCEMENT` | Someone copies us | Rights audit, then graded steps |
| `BRAND_PROTECTION` | Protect my brand | Filing and watch plan |
| `DOMAIN_DISPUTE` | Someone has my domain | Dates, rights, procedure choice |
| `COPYRIGHT_CONFLICT` | They say we copied the drawing | Authorship, access, similarity |
| `DESIGN_CONFLICT` | Same shape or interface | Design rights and dates |
| `UNFAIR_COMPETITION` | They imitate us, no mark | Competition facts and national rule |
| `REBRANDING_STRATEGY` | Should we change name? | `/branddesk:rebrand` |
| `IP_PORTFOLIO_STRATEGY` | Several brands, who owns what? | `/branddesk:portfolio` |
| `INTERNATIONAL_EXPANSION` | We launch in two new countries | Country matrix, filing order |

Write the stage and the intents in `intake.json`. In chat, state them in one line. Ask only if two readings lead to different work.

## Modes
| | quick | standard | deep |
|---|---|---|---|
| Use | First filter | Default | High stakes |
| Search levels | 1, 2, 3, exact company and domain | 1 to 7, main markets | 1 to 7, every market, with second-source checks |
| Minimum real searches | 4 | 10 | 25, at least 2 sources for each core country |
| Law | Knowledge base | Re-open what decides the outcome | Re-open every cited provision; research contrary case law |
| Roles | Main thread | Researcher, opposing, counsel | All roles, two research rounds |
| Adversarial rounds | 5 (short) | 1, 2, 5 | 1 to 6 |
| Case file | Optional | Yes | Yes, validated |
| Verdict limits | Never better than "no conflict seen in a first filter" | Normal | Normal |

Counts are floors, not goals. Blocked searches are logged but don't count. If the floor isn't reached, say so and name the mode actually achieved.

Three modes add work to a base mode:
- `--adversarial`: all six rounds, also in standard.
- `--international`: jurisdiction map first, then one block per country, Madrid versus national filings, language checks for each market.
- `--pre-filing`: per-element registrability, owner, specification, priority, filing order, last search close to the filing date.

## Flags
`--jurisdictions IT,EU,US` · `--goods-services "…"` · `--classes 9,42` · `--logo path` · `--company "…"` · `--first-use 2026-01-31` · `--target-market …` · `--expansion-market …` · `--deadline 2026-02-28` · `--case-file path` · `--budget "…"`

- Flags fill the intake. A value the user gives is a user statement, not an established fact.
- The old form still works: `<name> [logo path] [countries] [sector]`. Without a mode flag, use standard.
- `--deadline` moves the deadline block to the top, whatever the mode.
- `--budget` ranks options. It never lowers a legal risk.
- An unknown flag: say so and go on. Don't guess.

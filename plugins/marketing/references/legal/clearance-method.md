# Clearance method

How `/marketing:clearance` goes from a name and a logo to a reasoned opinion. All examples are invented.

## 1. Intake
Classify first (`intents-and-modes.md`). Then collect, asking only for what's missing and what the intent needs:
- **Sign:** exact name, spelling, pronunciation, logo files, tagline, translations and transliterations.
- **Goods and services:** today and in the next three years. Map them to Nice classes using the current edition.
- **Territory:** where they sell now, where they will within three years, where they manufacture.
- **Use:** first use date and proof for each country, turnover under the sign, advertising, domains, company name.
- **Filings:** own applications and registrations, with numbers, dates and status. Check them in the register.
- **Owner:** who owns the sign, the domains, the logo copyright and the code, and on what document.
- **Origin:** who designed the logo, with what tools, contract or assignment, inspiration used.
- **Trouble already there:** letters, oppositions, platform takedowns, customers who confused the brands.

**Deadlines first.** If a letter, an opposition, a lawsuit or an office action exists, work out the running term before anything else and put it at the top of every output. Recommend contacting a qualified IP attorney the same day. If the starting date is unknown, say that the term can't be computed and how to find the date.

## 2. Protectability
Place each element on the scale: **generic → descriptive → suggestive → arbitrary → invented**. "Acquired distinctiveness" is a separate finding and needs proof of use.

Analyse these separately: word alone, figurative version, symbol alone, combined sign, slogan, overall identity. For each one answer four different questions and never merge them:

| Question | Meaning |
|---|---|
| **Usable?** | Can they use it without hitting someone's right? |
| **Registrable?** | Will the office accept it? |
| **Enforceable?** | Once registered, what would it stop? |
| **Valuable?** | Does it help sell, whatever the law says? |

- Check every official language of the territory, plus slang, abbreviations and phonetic spellings.
- **Compounds:** a descriptive compound stays descriptive unless it is perceptibly more than the sum of its parts. Say what the "more" is. "AI", "Pro", "Hub" and similar add-ons rarely supply it.
- A stylised logo can get a weak word registered. It then protects the drawing, and barely stops others from using the word. Never present that registration as ownership of the word.
- **EU marks** fail if the ground exists in one part of the Union. Conversion doesn't help in that country.
- Acquired distinctiveness needs dated, territory-specific proof that the public links **this sign** to one business.
- A weak name is a fact to manage, not an automatic rebrand. See `risk-and-strategy.md`.
- Also check: deceptive meaning, geographical indications, emblems, offensive meaning in target languages.

## 3. Seven search levels
| Level | What | How |
|---|---|---|
| 1. Identity | Same sign, also ignoring case, spaces, accents | Registers, web, app stores, domains, company registers |
| 2. Spelling | Omissions, additions, swaps, prefixes, suffixes, compound parts | `variants` builds the queries; `similarity` orders the hits |
| 3. Sound | Same or close pronunciation **in the buyers' language** | `similarity --lang`; a human-sounding check by the linguistic analyst |
| 4. Concept | Same meaning, translation, synonym, opposite | Linguistic analyst |
| 5. Figurative | Symbol, layout, colours, concept | Open the images. `logo` for hashes and silhouettes; register image search; Vienna codes |
| 6. Unregistered rights | Company names, shop signs, domains, apps, real use | Business registers, RDAP, stores, marketplaces, social, press |
| 7. Commercial proximity | Do buyers, channels, purpose, price and typical suppliers overlap? | Compare the real offers. Nice classes are administrative |

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" variants "Brand" --lang it
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" similarity "Brand" "Brant" --lang it,en
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" logo ours.png theirs.png
```

**What the tools don't do.** Phonetic rules exist for it, en, es, fr and de, and only cover regular spelling. The logo command doesn't read text, compute embeddings or assign Vienna codes. A missing tool or language is "not computed", never zero similarity. No metric decides a conflict.

**Where to search:** TMview, EUIPO, WIPO Global Brand Database, national offices; DesignView; business registers; search engines, app stores, marketplaces, social platforms, press; registry RDAP. Links are in `kb/jurisdictions.json`.

**Access rules**
- Registers often block automation. Never bypass a CAPTCHA, a login or a rate limit. Give the user the link and the exact query, and ask for a screenshot or an export.
- Searching an unreleased name in a domain shop or a chatbot can leak it. Prefer registry RDAP and official databases, and warn the user before a new name goes to a third-party tool.
- A source that didn't work is a **gap**, never a "no result". A register page that keeps showing the previous results didn't work either: check that the query on screen is yours.
- Review every hit in the relevant classes, or state how many you reviewed out of the total.
- No internet at all: do levels 2 to 4 on the hits the user supplies, the protectability test and the plan. Mark the search INDETERMINATE.

## 4. Conflict scoring
For each serious hit, fill in the table. Give a reason for each score.

| Factor | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Visual similarity | none | some | high | near-identical |
| Phonetic similarity | none | some | high | near-identical |
| Conceptual similarity | unrelated or opposite | vague | same idea | same meaning |
| Goods/services | unrelated | remote link | similar or complementary | identical |
| Distinctiveness of the earlier sign | weak | normal | strong | famous |
| Territorial and market overlap | none | planned | partial | full |

How to weigh it:
- **Compare the whole impression**, through the eyes of an average buyer who remembers imperfectly. Dominant and distinctive elements weigh more; descriptive ones weigh little.
- **Weak common element:** often not enough for confusion, but never excluded in advance.
- **Interdependence:** very similar goods can make up for less similar signs, and the other way round.
- **Attention level:** expensive or professional purchases mean more careful buyers.
- **Double identity** is red without further scoring.
- **Reputation** is a separate track: unrelated goods don't save you.
- **Real confusion** (misdirected emails, reviews or payments) outweighs any theoretical score.

The number orders the hits. It doesn't decide the case: the written reasoning does.

**Strength of the earlier right.** Is it in force, or only an application? Old enough for a proof-of-use request? Filed in bad faith? Who owns it, and how often do they oppose or sue? Is the priority really earlier?

**Priority check.** Compare the earliest date each side can prove, country by country. The user may be the earlier one: then the opinion turns from defence to enforcement.

## 5. Levels per country
| Level | Meaning | Default advice |
|---|---|---|
| 🔴 **Critical** | Double identity, a famous mark, or an enforced earlier right on the same goods | Don't launch. If already in use: attorney now, prepare the exit |
| 🟠 **High** | Confusion is likely in a key market | Don't invest further in the sign until it's resolved; compare fixing it with a rebrand |
| 🟡 **Medium** | Arguable case, weak or possibly unused earlier right | Fix with specific steps before scaling |
| 🟢 **Low** | Only remote hits in what was searched | File quickly and set up a watch |
| ⚪ **Undetermined** | Key sources couldn't be searched | Finish the search before deciding |

Give a level **per country and per element** (name, logo, domain, company name). The level summarises the numeric scores in `risk-and-strategy.md`; it doesn't replace them.

## 6. Six adversarial rounds
| Round | Role | Output |
|---|---|---|
| 1 | `marketing:opposing-counsel` | The claim: right, ground, facts, burden of proof |
| 2 | `marketing:defense-counsel` | The defence, point by point; concessions |
| 3 | `marketing:opposing-counsel` | Reply: only to the defence |
| 4 | `marketing:defense-counsel` | Rejoinder: only to the reply |
| 5 | `marketing:independent-reviewer` | Who proves each point, without seeing which side the user is on where possible |
| 6 | `marketing:evidence-auditor` | Does each source say what the argument claims? |

- Label the debate: **"Simulated arguments prepared by AI roles. No party or lawyer wrote them."**
- Each point has an ID, and each answer names the point it answers. Silence counts as "not answered", not as a win.
- The conclusion rests on reasons and evidence, not on who spoke last, not on a vote. Agreement between roles isn't proof: they share the same model and the same file.
- If the rounds change nothing, say so. Don't invent disagreement.
- `marketing:red-team-reviewer` then attacks the final opinion itself.

Subagents can't start other subagents. The main thread runs the rounds, passes the files along, and takes the Chief Strategy Officer role at the end. Without subagents, play the roles one after the other, keep the outputs separate, and say that it was a single reviewer.

## 7. Wording rules
- Never "the name is free", "you're safe" or "registrable for sure". Write "no conflict found in <sources> on <date>" and list the gaps.
- Take a position. "It depends" is only acceptable when followed by what it depends on and what to do in each case.
- Separate law, fact and judgment. Express likelihood in words with a reason; no invented percentages.
- Say what the professional must check, precisely. Never end with a generic "consult a lawyer".

The report format is in `report-format.md`, the case file in `case-file.md`.

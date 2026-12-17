# Options in practice and Rebrand 2.0

The full list of 15 options and the criteria are in `risk-and-strategy.md`. Start from the smallest step that really solves the problem. For each option state **why it works, cost range, time, residual risk, and what it gives up**. Look up official fees; mark professional fees as estimates to confirm with quotes.

## 1. Practical warnings
| Option | Watch out for |
|---|---|
| File and watch | File before announcing. A watch costs little compared with a missed opposition term |
| Collect evidence | Dated proof for each country: invoices, ads, archived pages |
| Narrow goods or territory | It doesn't help if real use still overlaps |
| Add a distinctive element | Adding a house mark to someone else's distinctive mark often isn't enough |
| Redraw the logo | New design from zero, with documented authorship |
| Attack the earlier right | It can provoke a counter-attack. Check your own mark first. Attorney needed |
| Coexistence | Define goods, territories, logo, domains and growth. It can lower the value of the brand at exit |
| Licence or purchase | Approach through an attorney; don't reveal urgency |
| Defend | Budget for a loss as well |
| Rebrand | Cheaper early than late |

**If a cease-and-desist letter has arrived:** don't ignore it, don't answer on impulse, don't admit anything, don't delete evidence. Note the deadline, gather the facts, call an attorney. This plugin can prepare the brief, not send the reply.

## 2. Phase 1: retain or rebrand?
Recommend a rebrand clearly when **one** of these is true:
- a critical conflict in a core market, with no realistic smaller step;
- a famous mark on the other side;
- the planned expansion is blocked in a market that matters;
- exclusivity over the word is essential to the business model, and the word can't give it;
- fixing and defending costs more than changing, over three years;
- the sign has a harmful meaning in a target language.

Don't recommend it just because the name is descriptive, a weak or remote conflict exists, or someone got bored of the logo. First check whether the user holds the earlier right, and test the "keep and strengthen" scenario: keep the product name, add a distinctive symbol or house mark, register what is registrable.

```
keep_cost   = legal_fees + expected_loss (stated assumption × damages and forced change) + limits on growth
change_cost = design + legal clearance and filings + website/app/packaging + SEO and traffic loss
              + customer re-education + time
```
Use ranges, show the inputs and their origin, and say which input flips the result. If the inputs are missing, say that the comparison is qualitative.

**Depth:** logo only → name tweak → new name with the same identity → full rebrand. Choose the smallest one that removes the problem.

## 3. Phase 2: brand DNA
What must survive: promise, audience, tone, recognisable assets, words customers search for. What must go: the conflicting elements and their family. `marketing:brand-strategist` writes it from evidence.

## 4. Phase 3: names
1. **Brief:** positioning, territories, languages, class list, signs to stay away from.
2. **Generate 40–60** in at least five families: invented, arbitrary, suggestive, compound, story-based, foreign or classical roots. Families must differ in idea, not just in ending.
3. **Funnel,** saving every rejection and its reason in `.marketing/legal/naming.md`:

| Step | Test |
|---|---|
| 60 → 20 | Sound, spelling, meaning in every target language, distinctiveness |
| 20 → 10 | Exact and close search: registers, web, stores, domains |
| 10 → 5 | Positioning, audience, architecture fit, growth |
| 5 → 3 | Full clearance with adversarial rounds |
| 3 → 1 | User's choice, with a recommendation |

Numbers are ceilings. **If only one name survives, present one. If none survives, say so and generate again.** Never promote a weak name to fill a shortlist of three.

Names of third parties, celebrities and living people are out. So are near-copies of the old conflicting sign: the distance has to be visible, audible and conceptual.

## 5. Phase 4: logo
1. Start from the chosen name and `branding.md`. List the visual elements of the conflicting logos, so they can be avoided.
2. Draw up to 3 directions with different concepts, using `/marketing:brandcreate` and the `anti-slop.md` standard.
3. Test each: one colour, 16 px favicon, dark background, silhouette, next to the conflicting marks.
4. **The logo gets its own clearance:** trade mark images, designs, copyright, font and stock licences. A clean name doesn't clear the symbol.
5. **Authorship file:** dated drafts, source files, AI tools, prompts and human edits, written assignment of rights, font licences.

## 6. Phase 5: migration plan
Nothing here is executed without `/marketing:apply` and the user's approval. List for each item: owner, date, dependency, test, rollback.

| Area | Items |
|---|---|
| Legal | Filings before the announcement, company name, contracts, privacy notices, licences |
| Domains and SEO | Page-by-page 301, canonicals, sitemap, Search Console change of address, backlinks |
| Product | App stores, package registries, repositories, API hosts, OAuth client names and redirect URIs, webhooks, certificates |
| Communication | Email domains with SPF, DKIM and DMARC, templates, support, documentation |
| Marketing | Social handles, ads accounts, analytics, tracking, press kit |
| Customers | Notice, FAQ, "formerly X" **only if the old name can still be lawfully mentioned**, invoices, payment descriptors |

- **Continuity:** old and new run in parallel. Don't break logins, API keys, deep links or payments.
- **Rollback:** what can be undone, until when, and who decides. An announcement and a store rename are hard to undo.

## 7. Phase 6: afterwards
Keep the old domains if lawful. Watch traffic, branded searches, support tickets and confusion weekly for 90 days. Take a baseline snapshot with `/marketing:watch`. Review at 12 months.

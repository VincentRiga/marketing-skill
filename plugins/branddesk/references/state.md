# Project state: the `.marketing/` folder

All commands share state through a `.marketing/` folder at the root of the user's project, so every command can run on its own and pick up where the last one stopped. Create it on first use. Suggest adding it to `.gitignore` if it holds cost data the user doesn't want committed (ask; don't decide for them).

| File | Written by | Contents |
|---|---|---|
| `profile.md` | audit, costs | What is sold, to whom, B2C/B2B, markets and currencies (for guardrails), business model, current prices, sales channels, detected connectors, Stripe mode |
| `audit.md` | audit | Touchpoint inventory and principle findings |
| `competitors.md` | competitors | Competitor table: name, URL, tier, raw price, normalized monthly price, what's included, **source URL and fetch date for every price** |
| `costs.json` | costs | Inputs for `pricing-math.md`, each with `value`, `unit`, `source` (`user`, `stripe`, `shopify`, `estimate`) |
| `pricing.md` | pricing | Floor, market band, positioning, proposed price set with the math |
| `MARKETING_PLAN.md` | plan, auto | The plan (see `plan-template.md`), with an approval checkbox per line |
| `log.md` | apply | Append-only log of every write, with IDs and rollback steps |
| `results.md` | measure | Baseline vs after, per plan line |
| `debate/` | auto | Agent proposals and critiques, kept for transparency |
| `brand.md` | brand | Positioning, personas, voice, visual identity, proof bank, offer map, pillars, account diagnosis |
| `social/platform-specs.md` | social, post | Current platform specs with source URLs and fetch dates |
| `social/strategy.md` | social | Funnel mix, pillars × funnel, principles for posts, cadence, conversion paths, content plan |
| `social/posts/<post-id>.md` | post | Brief, final script, caption, hook variants, QA summary |
| `branding.md` | branding | Visual identity summary, design tokens (YAML), issues, missing assets |
| `branding/screenshots/` | branding | Page screenshots used in the audit |
| `creative/<date>-<slug>/` | brandcreate | Final graphics, editable sources, brief with alt text and cost |
| `ux-audit.md` | uxaudit, auto | Score per page and lens, findings U1…, slop tells, quick wins, redesign candidates |
| `ux/screenshots/` | uxaudit, auto | Page screenshots, mobile and desktop |
| `legal/clearance-<slug>.md` | clearance | Summary of the opinion, with a link to the case. **Confidential: keep out of git** |
| `legal/cases/<slug>/` | clearance | Full case file: intake, searches, evidence, arguments, risks, opinion (see `legal/case-file.md`). **Confidential** |
| `legal/portfolio.json`, `legal/portfolio.md` | portfolio | Ownership map, architecture, priorities. **Confidential** |
| `legal/watch/<slug>/<date>.json` | watch | Dated snapshots. Never overwritten |
| `legal/search-log.md` | clearance, rebrand | Every search: source, query, date, hits, gaps |
| `legal/naming.md` | rebrand | Naming brief, candidates, rejections with reasons, shortlist |
| `legal/rebrand-plan.md` | rebrand | Filing plan, logo authorship file, migration plan |
| `design/direction.md` | redesign | Goal per page, art direction, wireframes, copy, assets |
| `design/mockups/` | redesign | Rendered mockups for each direction |
| `design/<page>/` | redesign | Before/after screenshots of the changes made |

Before writing a file that exists, read it and update it; don't silently overwrite previous findings. Dates are absolute (YYYY-MM-DD).

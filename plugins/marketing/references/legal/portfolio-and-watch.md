# Portfolio and watch

## 1. Portfolio: facts before structure
**Never assume that one person or company owns everything.** For each asset record owner, proof and statement type: company name, house mark, product marks, sub-brands, logos, slogans, domains, social handles, app listings, code, content, design files.

Look for the gaps that hurt later:
- The mark is filed by a person, but the company uses it (or the other way round). Is there a licence?
- A sole proprietorship usually isn't separate from its owner; a company is. Check the country's rule, and plan the transfer before incorporation, investment or sale.
- Contractors, agencies and co-founders: is there a written assignment?
- Domains and store accounts in a personal or supplier account.
- Open-source and third-party material inside the product.

## 2. Four architectures
| Type | Works when | Cost and risk |
|---|---|---|
| `BRANDED_HOUSE` | One promise, one audience, small budget | One problem touches everything; the house mark must be strong |
| `HOUSE_OF_BRANDS` | Different audiences or reputations, products may be sold | Each brand needs its own clearance, filing and marketing |
| `ENDORSED_BRANDS` | Product names need trust or a distinctive anchor | The endorsement must be visible and consistent |
| `HYBRID_ARCHITECTURE` | Mixed cases, acquisitions | Needs written rules, or it becomes disorder |

Compare at least two, and the status quo, on: audience overlap, reputation spillover, distinctiveness of each name, filing and renewal budget, SEO, exit plans, management effort. A distinctive house mark can support a descriptive product name commercially, but it **doesn't make the product name distinctive**.

## 3. Registration priority
`P1` files now: distinctive, used or about to be, exposed, no blocking conflict. `P2` files at a defined trigger. `P3` watches only. `NONE` gives the reason. `INDETERMINATE` says which fact is missing.

Clear each sign on its own. A portfolio view never replaces a clearance.

Output: `portfolio.json` (schema `portfolio`) and `portfolio.md` with inventory, ownership gaps, architecture chosen and rejected, priorities, agreements to prepare (assignment, licence, coexistence between group brands), budget inputs, 12-month plan.

## 4. Watch: snapshot and comparison
`/marketing:watch <brand>` takes one dated snapshot and compares it with the previous one. **Nothing runs between two snapshots.** Never write "monitoring active" unless a scheduler has been created and one scheduled run has been seen to work.

Snapshot (schema `watch-snapshot`), in `.marketing/legal/watch/<slug>/<date>.json`:
- `parameters`: the same signs, variants, classes, offices and filters as last time. If they change, say so.
- `sources`: each with query and status.
- `items`: a stable `key`, such as office plus application number, domain name or app ID.

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/brandintel.py" watch diff old.json new.json
```
- `gone` lists items missing from a source that answered both times. `cannot_tell` lists those whose source failed at least once. Never report the second group as removed.
- New item: classify it as ignore, check, or act, with a reason. Compute an opposition date only from a publication date seen in the register.
- Cover: new filings, publications, oppositions, renewals, own deadlines, company names, domains, apps, visible use, and law changes in `kb check`.

**Scheduling.** The user decides. Options: the assistant's own scheduled tasks, cron, Windows Task Scheduler, or a professional watch service. Give the exact command for the one they use, for example a weekly `/marketing:watch <brand>`. Warn that registers may block automated runs, that an unattended run can't solve a CAPTCHA, and that a missed run must be visible. For rights that matter, recommend a professional watch as well.

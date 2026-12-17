---
name: watch
description: Takes a dated snapshot of registers, company names, domains, apps and visible use around a brand, compares it with the previous snapshot and reports what is new, changed or gone, with deadlines. It runs only when called and explains how to schedule it. Use when the user runs /branddesk:watch or asks to keep an eye on a trade mark, competitors' filings, oppositions, renewals or copycats.
argument-hint: "<brand> [--jurisdictions ...] [--classes ...] [--case-file path]"
---

# /branddesk:watch

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/legal/portfolio-and-watch.md` (section 4), `legal/case-file.md` and the "Brand clearance" section of `guardrails.md` in the same references folder.

**Say it plainly: this is a comparison on request, not active monitoring.**

## Steps

1. **Load** the latest snapshot in `.marketing/legal/watch/<slug>/`. Reuse its parameters. If there's none, take them from the case file or ask, and tell the user that this run is the baseline.
2. **Search** the same sources with the same queries. Use `branddesk:trademark-researcher` if it helps. A blocked source is `BLOCKED`, not empty.
3. **Save** `<date>.json`. Never overwrite an old snapshot.
4. **Compare** with `brandintel.py watch diff`. Without Python, compare the keys by hand and say so.
5. **Classify** every change: ignore, check or act, with a reason. Work out opposition and renewal dates only from dates seen in a register, and cite the rule.
6. **Check the law:** run `kb check` and report records that are old, about to change or newly in force.
7. **Report:** new, changed, gone, can't tell, sources not compared, running dates, next actions. Serious finding: propose `/branddesk:clearance`.
8. **Scheduling,** if asked: explain the options and give the exact command. Create a schedule only on an explicit request, and call it active only after one scheduled run has been seen to work.

Never file an opposition, contact anyone, or call the brand "monitored".

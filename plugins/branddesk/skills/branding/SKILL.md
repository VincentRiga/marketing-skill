---
name: branding
description: Analyze a website's visual branding, covering logo, colour palette, typography, spacing, imagery, components and contrast. Checks consistency across pages and whether the design helps selling (hierarchy, CTA, trust signals), then extracts reusable design tokens. Writes .marketing/branding.md. Read-only on the site. Use when the user runs /branddesk:branding or asks to analyze their site's branding, look, colours or fonts.
argument-hint: "[website URL or path to the site's code]"
---

# /branddesk:branding

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/branding/branding-audit.md` and follow it section by section. Also read `.marketing/brand.md` if it exists: the visual identity must express the strategic brand.

## Steps

1. **Locate the site.** Use the URL or path in the argument. Otherwise use the project's code, or ask for the URL.
2. **Extract from code.** Read CSS, Tailwind or theme config, token files, font imports, meta tags and logo files. List every colour and font actually used, with how often each appears.
3. **Look at the live site.** If a browser tool is available, open the key pages on desktop and mobile and take screenshots, saved to `.marketing/branding/screenshots/`. Without a browser, read the page HTML and say the visual check is partial.
4. **Measure.** Compute text/background contrast ratios for the main combinations (show the numbers). Check font licences when they're stated.
5. **Selling lens.** For each key page: value proposition above the fold, one dominant CTA, credible trust signals, hierarchy leading to price and CTA.
6. **Write `.marketing/branding.md`** with the summary, design tokens (YAML), issues table and gaps, as described in the reference.
7. **Report**: the identity in 3 lines, the top 5 issues, missing assets, and the next steps (`/branddesk:brandcreate` for missing assets, `/branddesk:uxaudit` for a full UI/UX conversion audit, `/branddesk:redesign` to rebuild a page).

If the logo or the name resembles another brand found along the way, flag it and recommend `/branddesk:clearance`.

This command never edits the site.

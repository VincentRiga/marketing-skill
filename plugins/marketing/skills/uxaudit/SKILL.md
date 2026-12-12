---
name: uxaudit
description: Studio-grade UI/UX and conversion audit of a website or web app. Screenshots key pages on mobile and desktop and scores each against ten lenses (clarity, hierarchy, CTA system, trust, offer and price presentation, friction, mobile, typography and layout, accessibility, performance). Flags AI-slop and template tells and writes located, evidenced fixes ranked by impact on sales to .marketing/ux-audit.md. Read-only. Use when the user runs /marketing:uxaudit or asks to analyze a site's UI/UX, design or visual sellability.
argument-hint: "[URL, local dev URL or path] [page names]"
---

# /marketing:uxaudit

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/design/ux-audit.md` and `${CLAUDE_PLUGIN_ROOT}/references/design/anti-slop.md`, and follow them. Also read `.marketing/profile.md`, `brand.md`, `branding.md` and `audit.md` if they exist.

This command is **read-only**: it writes only inside `.marketing/`.

## Steps

1. **Target.** Use the URL or path from the argument. Otherwise find the site in the project (run the dev server if needed and the user agrees), or ask for the URL. List the pages you'll audit and confirm them only if there are more than 8.
2. **Capture.** With a browser tool, screenshot each page at 390×844 and 1440×900 (full page and first screen) into `.marketing/ux/screenshots/`. Measure performance if a tool is available (Lighthouse, PageSpeed or browser performance APIs). Without a browser, audit the code and the HTML and mark the visual findings "unverified".
3. **Audit.**
   - With subagents, launch `marketing:ux-researcher` with the screenshot paths, the page code paths, the reference paths and the `.marketing/` context, and ask for its findings table.
   - Then have `marketing:design-director` review the findings and the screenshots: confirm, sharpen or reject each finding, add what's missing, and name the art-direction problem if there is one.
   - Without subagents, do both passes yourself, one after the other.
4. **Compute the numbers.** Contrast ratios for the main combinations, tap target sizes, font sizes and Core Web Vitals. Show the numbers, don't just say "low contrast".
5. **Write `.marketing/ux-audit.md`** in the format from the reference: verdict, scorecard, findings (U1…), slop tells, quick wins, redesign candidates.
6. **Report** in chat: the score /50, the biggest leak, the top 5 fixes with impact, and the slop tells.
   - Next steps: `/marketing:plan` to turn findings into approvable actions, or `/marketing:redesign <page>` to design and build a better page.
   - Also suggest `/marketing:branding` if the tokens are missing, and `/marketing:brandcreate` for missing assets.

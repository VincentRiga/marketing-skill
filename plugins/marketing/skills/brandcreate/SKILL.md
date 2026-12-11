---
name: brandcreate
description: Create on-brand graphics on the user's request, such as Instagram posts, carousel slides, story frames, reel covers, ad creatives, banners, OG images, email headers and highlight covers. It uses the design tokens from /marketing:branding, renders text-heavy graphics with code (HTML/SVG to PNG) and uses a connected image-generation tool for imagery only after stating the cost. Saves files and sources and never publishes. Use when the user runs /marketing:brandcreate or asks to create a graphic, banner, post image or creative.
argument-hint: "<what to create> [format] [count]"
---

# /marketing:brandcreate

Reply in the user's language. Read `${CLAUDE_PLUGIN_ROOT}/references/branding/creative-production.md`, `${CLAUDE_PLUGIN_ROOT}/references/social/qa-checklist.md` and `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md` (the "Social content" section).

## Steps

1. **Tokens.** Read `.marketing/branding.md`. If it's missing, offer to run `/marketing:branding` first; if the user declines, ask for primary colour, fonts and logo, and save them as a minimal token set.
2. **Brief.** Turn the request into a brief as the reference describes. If it points to a `/marketing:post` script or a plan line, take the copy from there. Ask one short question only if something essential is missing (format, message).
3. **Method.** Detect the rendering options and pick the method from the reference's table. Say which one you're using.
   - **Image generation that costs credits:** state the tool, the number of images and the estimated cost, then wait for the user's yes before generating.
4. **Produce.** Create the graphics at the exact size from `.marketing/social/platform-specs.md` (refresh it if it's missing or stale), or at the size the user asked for. Overlay text with code, not inside AI images. Produce the variants asked for, defaulting to 1.
5. **Review.** Run the visual QA. With subagents, have `marketing:creative-director` review the rendered files and the brief, and add `marketing:compliance` when there are claims or people. Fix the failures once.
6. **Save** to `.marketing/creative/<YYYYMMDD>-<slug>/`: the final files, the editable sources (HTML/SVG, prompts) and `brief.md` with alt text.
7. **Show** the result (open or send the files), with the path and up to 2 targeted variation ideas.

Never publish, upload to social or ad accounts, or send the graphics anywhere unless the user explicitly asks for that exact action.

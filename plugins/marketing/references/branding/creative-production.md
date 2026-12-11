# Creative production

Used by `/marketing:brandcreate`. It produces on-brand graphics on request: social posts, carousel slides, story frames, reel covers, ad creatives, banners, OG images, email headers, highlight covers, mockups.

## 1. Brief (ask only what isn't clear)
- What: asset type and use (feed post, story, ad, web banner…), how many, variants.
- Message: headline, supporting text, CTA, taken from the user, an approved `/marketing:post` script, or the plan. Claims only from the proof bank in `brand.md`.
- Format: size and ratio. For social formats read `.marketing/social/platform-specs.md`; don't use remembered numbers.
- Visual direction: photo, illustration, typographic, product shot; any assets to use (the user's own photos, logo).

## 2. Choose a production method (detect what's available, say which you use)
| Method | When | Notes |
|---|---|---|
| **Code-rendered** (HTML/CSS or SVG → PNG/PDF via a headless browser or the browser tool's screenshot) | Typographic posts, carousels, banners, templates, anything with exact brand fonts, colours and text | Pixel-exact, free, repeatable, editable. Default for text-heavy graphics |
| **Image-generation tool** (any connected image or video generation MCP or tool) | Photographic or illustrative scenes, backgrounds, product-in-context mockups | **Usually costs credits**: state the tool and estimated cost, and ask before generating. Don't render text inside AI images; overlay text with code instead |
| **Design tool connector** (e.g. a connected design app) | When the user works in that tool and wants editable files there | Create drafts only |
| **Spec only** | No rendering capability | Deliver a precise spec (layout, coordinates, tokens, copy) and an SVG if possible |

## 3. Rules
- **Tokens first:** colours, fonts, radius, logo and imagery style come from `.marketing/branding.md`. If it's missing, run `/marketing:branding` first, or ask the user to accept a minimal token set.
- **Hierarchy:** one focal point, one message, one CTA. Text readable at phone size; keep important content inside platform safe zones.
- **Contrast:** text vs background meets WCAG AA.
- **Assets and licences:** use only the user's own assets, licensed fonts, and licensed or generated imagery. No other brands' logos or trademarks, no celebrities, no real people without consent.
- **AI imagery:** never present AI-generated people as real customers or staff. Label AI-generated content where the platform or law requires it.
- **Originality:** don't imitate another brand's or creator's recognisable look.
- **No publishing:** output files only.

## 4. Output
Save to `.marketing/creative/<YYYYMMDD>-<slug>/`:
- final files (PNG/JPG/PDF/SVG) named `<slug>-<format>-v<n>.<ext>`;
- source files (HTML/SVG and the generation prompts used), so the user can edit and re-render;
- `brief.md`: brief, tokens used, method, cost if any, alt text for each image.

Show the result to the user (open or send the file), then offer at most 2 targeted variations.

## 5. Review
Before showing: check every item of `qa-checklist.md` that applies to visuals (hierarchy, readability, safe zones, claims, licences, originality). With subagents, ask `marketing:creative-director` to review the rendered files plus the brief, and `marketing:compliance` when the graphic makes claims or shows people.

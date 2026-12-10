---
name: post
description: Write production-ready Instagram post scripts at agency standard (reel, carousel, single image or story sequence), with hook, timed beats, on-screen text, voiceover, shot list, caption, CTA, cover and alt text, each tied to a pillar, funnel stage, offer and metric, reviewed against an agency QA checklist. Writes files only, never publishes. Use when the user runs /marketing:post or asks for an IG post, reel or carousel script.
argument-hint: "<idea ID from the plan | topic> [format] [count]"
---

# /marketing:post

Reply in the user's language; write the scripts in the brand's language and voice.

Read: `${CLAUDE_PLUGIN_ROOT}/references/social/formats.md`, `hooks.md`, `qa-checklist.md`, `platform-specs.md` (same folder), the principle cards you use from `${CLAUDE_PLUGIN_ROOT}/references/principles/`, and `${CLAUDE_PLUGIN_ROOT}/references/guardrails.md`.

## Steps

1. **Require the brand.** No `.marketing/brand.md` → stop and run `/marketing:brand` first. Read `.marketing/social/strategy.md` if present; if the argument is an idea ID, take its brief from there.
2. **Brief.** Fill the brief header from `formats.md`. If the format, stage or offer isn't clear from the argument and the strategy, ask one short question rather than guessing. The proof used must come from `brand.md` §5.
3. **Draft.** Write the full script for the format, plus the caption block, plus 2 alternative hooks of different types.
   - With subagents: brief `marketing:scriptwriter` with absolute paths to `brand.md`, `strategy.md`, the reference files and the cards, and the brief header.
4. **Review.** Run the QA checklist.
   - With subagents: launch `marketing:creative-director` (craft and strategy) and `marketing:compliance` (honesty and law) in parallel on the draft. Send failures back to the scriptwriter once for revision, then re-check only the failed lines.
   - Without subagents: do the review yourself, item by item, and fix the failures.
5. **Save** to `.marketing/social/posts/<post-id>.md`: the brief, the final script, the caption, the hook variants, and a QA summary (pass/fail per section and any open "needs permission" or "needs proof" items).
6. **Present** the script in chat in a readable layout, list open items (consent, permissions, proof to collect), and say how to measure it.

## Rules
- Original work only: never reproduce another account's scripts, formats or visual look.
- Never publish, schedule, boost, or reply to comments or DMs from this command. If the user wants drafts in a scheduler, that's a separate, explicit request; follow the "Social" rules in `guardrails.md`.
- For a batch (`count` > 1), vary formats, hook types and pillars according to the strategy mix.

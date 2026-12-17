# marketing-skill

Turn the way you sell today into a revenue machine, from inside Claude Code.

The `marketing` plugin audits your project, researches competitors, works out your costs, proposes competitive and optimal prices plus conversion changes grounded in behavioral economics (framing, anchoring, decoy, scarcity, and more), and, once you approve the plan, executes it through Stripe, Shopify or code edits. It also has an autonomous mode, where a team of subagents debates the plan before you see it, and a social module that analyzes your brand, builds a strategy for selling through Instagram, writes production-ready post scripts, audits the visual branding of your site and creates on-brand graphics on request. A design-studio module audits your site's UI/UX for conversion and redesigns pages to a high-end standard, with no AI slop. A brand-intelligence module checks names and logos for international conflicts, has AI counsel argue both sides, writes a sourced opinion with risks by country, organises brand portfolios, and plans a rebrand when one is justified.

## Install

```
/plugin marketplace add VincentRiga/marketing-skill
/plugin install marketing@marketing-skill
```

Then run `/marketing:help`, or go straight to `/marketing:auto` in your project.

## What's inside

See [plugins/marketing/README.md](plugins/marketing/README.md) for commands, principles, the agent team, and the safety model.

## Contributing a principle

Copy any card in `plugins/marketing/references/principles/`, keep the same sections (definition, signals, before/after, implement, don't use when, guardrail, measure, conflicts), and open a PR. Cards that encourage deceptive practices won't be merged.

## Disclaimer

The guardrails reference consumer-protection rules and the brand module analyses trade mark law, but this plugin does not replace a lawyer or a financial adviser. You are responsible for the prices and claims you publish and the signs you use. See [CHANGELOG.md](CHANGELOG.md) for what changed.

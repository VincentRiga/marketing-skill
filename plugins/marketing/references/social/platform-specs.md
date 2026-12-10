# Platform specs: look them up, don't remember them

Instagram (and every other platform) changes lengths, ratios, slide limits, safe zones, audio rules and ranking guidance often. This plugin deliberately ships **no hardcoded numbers**.

At the start of `/marketing:social` or `/marketing:post`, if `.marketing/social/platform-specs.md` is missing or older than 60 days:
1. Use web search/fetch to read the platform's **official** sources (help centre, creators/business blog, official announcements). Prefer official pages over blogs.
2. Record, with source URL and fetch date:
   - feed post and carousel ratios and pixel sizes;
   - carousel slide limit;
   - reel length limits and the recommended ratio;
   - story and reel safe zones (where UI covers the image);
   - caption length limit and how many characters show before "more";
   - hashtag limit and current official guidance on hashtags;
   - audio/music rules for business accounts;
   - branded-content / paid-partnership labelling rules;
   - any current official guidance on what the ranking favours (originality, watch time, shares, etc.).
3. Save to `.marketing/social/platform-specs.md`.

No web access → ask the user to confirm the few numbers the script needs, and write "(unverified)" next to any number you use.

Never present unofficial "algorithm hacks" as facts.

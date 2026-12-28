# Daily news update — rules

Goal: keep `news.json` fresh for the viceversa site's News page
(audience: electronic producers, minimal / house / electro, mixing & mastering).

## Each run
1. Read `news.json`.
2. Find 3–6 NEW items from the last ~3 days with WebSearch (standard mode; several searches in one turn),
   e.g. "new plugin released", "new synthesizer announced", "drum machine announced", "mastering plugin",
   "DAW update Ableton Logic", "Eurorack module announced". Prefer original sources and specialist press
   (Sound On Sound, MusicRadar, Gearnews, MusicTech, Synthtopia, CDM, KVR, the maker's own site).
   Use WebFetch only on result URLs if a detail is unclear.
3. Skip anything already in the file (same product or same url), rumours, deals/discounts, sample packs, and non-music tech.
   `url` must be an article (or maker's page) about that ONE product: never a round-up, weekly list, tag, category or
   home page, and never the same url for two items. If a product appears only in a round-up, search for its own page;
   if there is none, skip it. The site hides items that break this rule.
4. For each item write:
   - `date`: publication/announcement date, YYYY-MM-DD (only if you can see it; otherwise skip the item)
   - `kind`: "software" or "hardware"
   - `title`: maker + product, e.g. "Arturia Pigments 7"
   - `summary`: 20–35 words in ENGLISH, written in your own words. Never copy or closely mirror
     the article's sentences, no quotes. Say what it is and why a producer would care.
   - `source`: publication name; `url`: link to the article (https)
5. Put new items first, keep the newest 60 overall, set `updated` to today (Europe/Rome).
6. Validate the JSON (`python3 -m json.tool news.json`), commit "News YYYY-MM-DD", push to main.
   If nothing new is worth adding, change nothing and don't commit.

Do not touch any other repository. Do not send messages or notifications.

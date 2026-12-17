---
type: Reference
title: "Stack"
---

# Stack

**PROPOSED** (2026-12-17, Claude, the Hierarch platform standard): code lives in `bell-hierarch/neverforgetfc` on GitHub. One Cloudflare Worker with static assets (`wrangler.jsonc`, `worker/index.js`), deployed by Workers Builds from GitHub; `main` is production, other branches get Preview URLs; noindex everywhere until launch; secrets only as Worker secrets. Departures go in `../EXCEPTIONS.md`.

**PROPOSED** (2026-12-17, Claude) for the real game, so answers never reach the browser:
- Cloudflare D1 holds the player database (one row per player, club and season), the daily puzzles and the pick counts.
- The browser gets only the day's 11 question texts. It posts each answer to the Worker (`/api/answer`), which matches it, records the pick and returns the player's name, share and points.
- Pick counts are per answer per day, no personal data.

**Domain** (checked in Namecheap on 2026-12-17): neverforgetfc.com is registered in James's Namecheap account (registered 2026-12-16, expires 2027-12-16), on Namecheap's default nameservers. **OPEN**: move DNS to Cloudflare and connect Workers Builds (James, in the Cloudflare dashboard).

**Launch checklist** (when James signs off): set `INDEXABLE` to `"true"` in `../wrangler.jsonc`, remove the `noindex` meta tag from `../site/index.html`, and replace `../site/robots.txt` (it disallows everything).

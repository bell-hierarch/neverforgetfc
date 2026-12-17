---
type: Reference
title: "Stack"
---

# Stack

**PROPOSED** (2026-12-17, Claude, the Hierarch platform standard): code lives in `bell-hierarch/neverforgetfc` on GitHub. One Cloudflare Worker with static assets (`wrangler.jsonc`, `worker/index.js`), deployed by Workers Builds from GitHub; `main` is production, other branches get Preview URLs; noindex everywhere until launch; secrets only as Worker secrets. Departures go in `../EXCEPTIONS.md`.

**DECIDED** (James, 2026-12-17): host on a Cloudflare Worker (workers.dev) first, not the live domain.

**PROPOSED** (2026-12-17, Claude) for the real game, so answers never reach the browser (full design: `../shared/build-spec.md`):
- Cloudflare D1 database `neverforgetfc` (created 2026-12-17, WEUR) holds runtime tables only: players and their name keys, each day's rounds, valid answers and pick counts (`../migrations/`). The full player-club-season database stays offline in `stages/01_data/output/`.
- The browser gets only the day's 11 question texts (`GET /api/day`). It posts each answer to the Worker (`POST /api/answer`), which matches it, records the pick and returns the player's name, share and points (`../worker/api.js`).
- Pick counts are per answer per day, no personal data.

**Domain** (checked in Namecheap on 2026-12-17): neverforgetfc.com is registered in James's Namecheap account (registered 2026-12-16, expires 2027-12-16), on Namecheap's default nameservers. **OPEN**: move DNS to Cloudflare and connect Workers Builds (James, in the Cloudflare dashboard).

**Launch checklist** (when James signs off): set `INDEXABLE` to `"true"` in `../wrangler.jsonc`, remove the `noindex` meta tag from `../site/index.html`, and replace `../site/robots.txt` (it disallows everything).

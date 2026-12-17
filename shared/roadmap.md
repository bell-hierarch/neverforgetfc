---
type: Reference
title: "Roadmap"
---

# Roadmap

Status: PROPOSED order (Claude, 2026-12-17). The items come from James's handoff brief; the order is a suggestion. Milestones with their done-when checks are in [build-spec.md](build-spec.md#10-build-order).

## Built

- Playable mock-up, one HTML file, no backend: `../site/index.html` (copied from the artifact on 2026-12-17, font now self-hosted). Sample data only. Brought up to the artifact on 2026-12-17 (A3 home, Jersey 15 self-hosted), with pop-up question cards and the XI filling up.
- Architecture slice: D1 database `neverforgetfc` with the runtime schema, and the Worker's `/api/day` and `/api/answer`, tested on sample data by `npm run smoke` (2026-12-17). The page does not call the API yet.

## Still to build

1. **Player database.** A per-season appearance and goal table for every Premier League squad since 1992, with nationality and position. Data strategy done (spine DECIDED 2026-12-17, [links.md](links.md)); output lands in `../stages/01_data/output/` as `players.sqlite`.
2. **Question generation and checking.** Generate candidate questions from the database, check each has enough valid answers, and keep a dated bank (`../stages/02_questions/`).
3. **Page on the API.** The API exists; switch `site/` from in-page answers to `/api/day` and `/api/answer`.
4. **Live pick-rate counting**: built in the API with a stand-in cold-start blend; swap in the spec's formula once it is ingested.
5. **Daily puzzle rotation**, including the regional league rotation at tiers 6 to 9, and real club tables.
6. **Saved progress per day.**
7. **Polish inside the Teletext look**: check the font and sound on real phones, rename the BBC-named tier, decide the open questions in `../setup/questionnaire.md`.

---
type: Reference
title: "Roadmap"
---

# Roadmap

Status: PROPOSED order (Claude, 2026-12-17). The items come from James's handoff brief; the order is a suggestion.

## Built

- Playable mock-up, one HTML file, no backend: `../site/index.html` (copied from the artifact on 2026-12-17, font now self-hosted). Sample data only.

## Still to build

1. **Player database.** A per-season appearance and goal table for every Premier League squad since 1992, with nationality and position. Strategy is being written in a separate thread; output lands in `../stages/01_data/output/`.
2. **Question generation and checking.** Generate candidate questions from the database, check each has enough valid answers, and keep a dated bank (`../stages/02_questions/`).
3. **Server-side answer checking** in the Worker, with D1, so answers never ship to the browser.
4. **Live pick-rate counting**, with the spec's cold-start blend for early players.
5. **Daily puzzle rotation**, including the regional league rotation at tiers 6 to 9, and real club tables.
6. **Saved progress per day.**
7. **Polish inside the Teletext look**: check the font and sound on real phones, rename the BBC-named tier, decide the open questions in `../setup/questionnaire.md`.

---
type: Guide
title: "03 Game (Layer 2)"
---

# 03 Game (Layer 2)

One job: change the game people play (`site/`, `worker/`).

## Inputs
- Layer 3: `../../_config/game-design.md`, `../../_config/look-and-feel.md`, `../../_config/naming-and-rights.md`
- Layer 3: `../../shared/build-spec.md` (API, D1 tables, scoring) and `../../shared/runbook.md` (local run, smoke test, migrations)
- Layer 4: `../02_questions/output/` once the game reads real questions

## Process
1. Apply `site-ux`, then `design-taste-frontend` and `impeccable`, inside the Teletext look; `modern-web` for the HTML, CSS and JavaScript.
2. Check at phone width with sound and the VT323 font actually loading.
3. Keep answers out of anything sent to the browser once the game is live.

## Outputs
- Changes to `../../site/`, `../../worker/` and `../../migrations/` in a PR, with `npm run smoke` passing, with screenshots at phone width in `output/YYYY-MM-DD/`.

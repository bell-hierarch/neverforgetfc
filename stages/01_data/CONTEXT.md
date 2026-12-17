---
type: Guide
title: "01 Data (Layer 2)"
---

# 01 Data (Layer 2)

One job: build and refresh the player database every question is checked against. No questions, no game code.

## Inputs
- Layer 3: `../../_config/naming-and-rights.md` (licences and what may be stored)
- Layer 3: the data strategy (`../../shared/links.md`) and section 2 of `../../shared/build-spec.md` (tables and columns)

## Process
1. Apply the sourced-facts skill. For each source, record its URL, licence and the date it was pulled before using it.
2. Load every Premier League squad since 1992-93: one row per player, club and season, with appearances, goals, position and nationality.
3. Cross-check a sample against a second source and list mismatches rather than guessing.

## Outputs
- `output/YYYY-MM-DD/`: `players.sqlite` (tables in `../../shared/build-spec.md`, section 2), a `sources.md` table of source | licence | pulled on | rows, and `check.md` (first line `pass` or `fail: <why>`).

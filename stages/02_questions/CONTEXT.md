---
type: Guide
title: "02 Questions (Layer 2)"
---

# 02 Questions (Layer 2)

One job: write and check the daily 11 questions, one per shirt.

## Inputs
- Layer 3: `../../_config/game-design.md` (question kinds, shirt order, scoring), section 3 of `../../shared/build-spec.md` (question format, priors)
- Layer 4: the latest `../01_data/output/` that passed its check

## Process
1. Pick a position for each shirt and a constraint of one of the known kinds (appearances outside the Big Six in a window, nationality or region, career-long rule).
2. Query the database for every valid answer. Drop a question with too few answers for the rare tiers (threshold in `game-design.md`).
3. Vary eras and kinds across the 11 so a day is not all one decade.

## Outputs
- `output/YYYY-MM-DD/questions.md`: the 11 questions in shirt order, each with its count of valid answers and the query used. Answer lists stay in the database, never in this file once the game is live.
- `output/YYYY-MM-DD/day.sql`: the D1 rows for that day (`rounds`, `round_answers`, any new `players` and `player_names`), loaded after review as in `../../shared/runbook.md`.

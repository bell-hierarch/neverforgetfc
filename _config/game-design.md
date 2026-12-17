---
type: Reference
title: "Game design"
---

# Game design

Source: James's handoff brief ([raw](../raw/2026-12-17-handoff-brief.md)) and the mock-up ([raw](../raw/2026-12-17-mockup.html)). The original Gemini master spec is not in the repo yet; where it rules, this page says so and the rule is OPEN until it is ingested.

## A day

- **DECIDED** (James, 2026-12-17): 11 questions a day, one per shirt in a 4-4-2. The finished XI is the share token for WhatsApp at the end.
- **DECIDED** (James, 2026-12-17): you name one obscure Premier League player per shirt. The fewer people who would give that answer, the more it scores.
- **PROPOSED** (from the mock-up): rounds go in shirt order 1, 2, 5, 6, 3, 7, 4, 8, 11, 9, 10 (keeper, then back four, then midfield, then strikers). Each round has a short read beat, then a 25-second clock. Typed answers tolerate typos and accents. A bare surname resolves to the best-known matching player. A player can only be used once per XI.

## Questions

- **DECIDED** (James, 2026-12-17): era is open. Each question sets its own window; questions are not limited to 2001 to 2016.
- **DECIDED** (James, 2026-12-17): questions are constrained. The model is "Name a right-back who played 50+ times for a club outside the Big Six between 1992 and 1998".
- Question kinds so far: (1) appearances for clubs outside the Big Six in a window, (2) nationality or region, (3) career-long rules, such as never played for a Big Six club.
- **PROPOSED**: a question is only published once the player database confirms at least 30 valid answers, so the rare tiers can exist. Who counts as the Big Six (Arsenal, Chelsea, Liverpool, Manchester City, Manchester United, Tottenham) is PROPOSED and should be fixed in one place in the data.

## Scoring

- **PROPOSED** (from the mock-up; the spec's scoring formula still stands per the brief and is OPEN until ingested): six rarity tiers by the share of players who gave that answer.

| Points | Mock-up name | Share of players who gave it |
| --- | --- | --- |
| 10 | Poster boy | 20% or more |
| 15 | Hipster trap | 12% to 20%, or a known cliché pick |
| 30 | (see note) | 5% to 12% |
| 60 | Streets baller | 1.5% to 5% |
| 85 | Pure heritage | 0.5% to 1.5% |
| 100 | Streets immortal | under 0.5% |

Maximum 1,100 points a day. A skipped or timed-out round scores 0. Note: the mock-up names the 30-point tier after a BBC programme; that breaks `naming-and-rights.md` and must be renamed (OPEN, `../setup/questionnaire.md`).

- **OPEN**: live pick-rate counting with the spec's cold-start blend for the first players of the day (spec not yet ingested).

## The climb

- **DECIDED** (James, 2026-12-17): direction is up. Never Forget FC start 21st in the bottom division, below FC Clacton in the Essex Senior League, and climb towards 1st in the Premier League.
- **DECIDED** (James, 2026-12-17): Never Forget FC is a real row in the table. Each club it passes drops a place and is renumbered. It is not a floating marker.
- **PROPOSED** (from the mock-up): 180 clubs across 9 tiers of 20; points map linearly to rows (1,100 points = top of the Premier League). A "PROMOTED!" banner fires at each tier boundary.
- **OPEN**: the regional league rotation at tiers 6 to 9 (from the spec). Club tables in the mock-up are illustrative, not the current season.

## Full time and share

- **PROPOSED** (from the mock-up): a 4-4-2 pitch, a captain's armband for the rarest pick, a replay of the climb, and share text: an emoji XI by tier, the captain, the points and the final place ("one place above ..."), ending with the site address.
- **OPEN**: saved progress per day (one attempt per day, resume on reload).

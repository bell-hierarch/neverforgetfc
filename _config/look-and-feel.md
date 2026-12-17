---
type: Reference
title: "Look and feel"
---

# Look and feel

- **DECIDED** (James, 2026-12-17): Teletext is the pinned aesthetic. The earlier Gemini render was judged a bit off; design skills are applied within the Teletext look, never instead of it.
- **PROPOSED** (from the mock-up): one Teletext page, the eight Teletext colours only (black, white, yellow, cyan, green, magenta, red, blue), the VT323 pixel font for body and tables and Jersey 15 for the hero, date bar, buttons and cards (both self-hosted, SIL OFL 1.1), built for phone width first. **DECIDED** (James, 2026-12-17): the A3 home screen (pitch over a league table) and Jersey 15 as the hero font.
- **DECIDED** (James, 2026-12-17): the game is called Streets XI; the club you manage stays Never Forget FC. The home hero is "STREETS XI" painted in white line-marking on a striped pitch (option 3 of five), with the date and next-XI clock under it. The "P302 FOOTYTEXT" header row and the cyan strip are gone from home and game; a small "MOCK-UP · SAMPLE DATA" line stays under the hero (hard rule). Share text opens "STREETS XI #01 · NEVER FORGET FC" and links streetsxi.com (not registered yet).

## The table and the climb

- **DECIDED** (James, 2026-12-17): the animation overlays the table. The table fills the screen; weather and pixel scenes are drawn on top of it during the climb. This replaces the spec's separate "ground cam" docked above the table, which felt too like the original Krillion site.
- **DECIDED** (James, 2026-12-17, replaces "weather follows the tier"): the 11 questions run through a football season, August (question 1) to May (question 11), and the weather and sky follow the month. Christmas is an Easter egg mid-season.
- **PROPOSED** (Claude, 2026-12-17): AUG sun, SEP clear, OCT falling leaves at dusk, NOV fog, DEC light snow, BOXING DAY (question 6) snow with fairy lights on the stand and a sleigh over the ground, JAN snow, FEB storm, MAR rain, APR showers, MAY sun. Daylight sky in late summer and May, dusk in autumn and spring, night in midwinter; the pitch goes frosty in December and January. The month shows in the tier chip. The pixel scenes during the climb still follow the tier.
- Scenes (from the brief): a tractor, the physio, a burger van, a loose terrier and steward, pie and Bovril, and a TV blimp.

## The ground behind the table

- **DECIDED** (James, 2026-12-17): no plain black behind the table; a stadium that gets bigger as you go up the leagues.
- **PROPOSED** (Claude, 2026-12-17): a pixel ground drawn behind the table (`#bg` in `../site/index.html`), with the table cells slightly see-through. At the bottom it's a park pitch with hedges, two floodlight poles and a small stand. It gains terraces, advertising boards and more pylons, then a roof with roof lights, and becomes a full three-tier bowl with a scoreboard in the Premier League. The crowd is muted so the table stays readable. The weather is still drawn on top.
- **PROPOSED** (Claude, 2026-12-17, at James's request): on a wide screen the ground fills the whole window; the table, question cards and panel stay in a 520px column in the middle. Phones are unchanged.

## The question flow

**PROPOSED** (Claude, 2026-12-17, after playing the reference game krillion.io at phone width as James asked). What it does, and how ours maps to it:

| Reference game | Never Forget FC |
| --- | --- |
| The world (sea, depth ruler) fills the screen; a progress row of 7 squares sits at the top | The league table fills the stage; the XI fills up on a small pitch under it, each shirt coloured by its tier |
| Each prompt pops up as a card over the world (fades and rises in with a slight overshoot, about 0.7 s) with a 3-second read beat before the clock | Each question pops up as a Teletext card over the table: blue header bar with shirt and round, white question, cyan hint. The 2.2-second read beat stays |
| Answer box, clock and submit are docked at the foot | Clock bar, answer box and ENTER sit in the question card, straight under the question, with a big yellow answer field that takes focus (James, 2026-12-17: the docked box was too hard to see). Hints and SUB OFF stay under the pitch |
| On submit the card folds away (rises, shrinks, fades, about 0.6 s), the answer flashes up as a chip and the krill sinks past labelled tier lines | The card folds away the same way, the surname flashes up in its tier colour, and Never Forget FC climb the table past clubs and tier banners |
| A result card names the tier and points, then waits for DESCEND | A result card names the tier, points and share, then waits for NEXT SHIRT (FULL TIME after shirt 11) |

Borrowed: the pop-up and fold-away rhythm and the pause before the next prompt. Not borrowed: its look, names, sea theme or wording (`naming-and-rights.md`).

## Checks

- Phone width first (about 360 to 430 px); nothing scrolls sideways.
- `prefers-reduced-motion` turns the climb into a jump and drops the scenes.
- Sound is off until the player taps; a sound toggle is always visible. OPEN: the brief says sound and font were not checked in the earlier test renders.

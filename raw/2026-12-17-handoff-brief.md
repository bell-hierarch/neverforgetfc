---
type: Source
title: "Never Forget FC handoff brief (James, 17 Dec 2026)"
resource: "Claude project NeverForgetFC, project chat, James's first message, 2026-12-17"
---

I'm handing over I'm handing over an ideation chat from Claude to Claude Code. We want to create a new project for building out the Carillion style game based on football, and in particular obscure footballers, which has the table mechanism for going up the tables plus the 11 side. I want to apply the same venture architecture that I've applied for my other projects. So I have linked the hierarch repos to this project, and we'll look to create a new one. This is a bit of fun project, so not one for necessarily commercial, just want to try and build the game. So we will need to identify data sources for getting all the Premier League squads since 1992, since its inception. So develop a data strategy for me to be able to identify it, as well as similar to Carillion, we want 11 questions or prompts a day to build out a football 11 as the token for WhatsApp at the end.

Never Forget FC: handoff brief
What it is
A daily browser football trivia game for neverforgetfc.com, in a Teletext page style (header "P302 FOOTYTEXT"). You name one obscure Premier League player for each shirt in a 4-4-2. The fewer people who would give that answer, the more points it scores, and the higher your team climbs the English football pyramid.
Decisions made in this chat

* Direction is up. Never Forget FC start 21st in the bottom division (below FC Clacton in the Essex Senior League) and climb towards 1st in the Premier League. The original spec had a marker dropping; a toggle for that still exists in the mock-up but climbing is the choice.
* Never Forget FC is a real row in the table. Each club it passes drops a place and is renumbered. It is not a floating marker.
* The animation overlays the table. The table fills the screen; weather and pixel scenes are drawn on top of it during the climb. This replaces the spec's separate "ground cam" docked above the table, which felt too like the original Krillion site.
* Weather follows the tier. Fog at the bottom, then driving rain, mist, drizzle, and clear starlit skies at the top. Scenes include a tractor, physio, burger van, loose terrier and steward, pie and Bovril, and a TV blimp.
* Era is open. Not limited to 2001–2016; each question sets its own window.
* Questions are constrained. The model is "Name a right-back who played 50+ times for a club outside the Big Six between 1992 and 1998". Three kinds are used so far: appearances outside the Big Six in a window, nationality or region, and career-long rules (never played for a Big Six club).
* Look and feel. Teletext is the pinned aesthetic; the earlier Gemini render was judged a bit off, and your design skills are to be applied within that look.

What the mock-up does
One HTML file, no backend, tested at phone width.

* 11 rounds in shirt order (1, 2, 5, 6, 3, 7, 4, 8, 11, 9, 10), 25-second clock after a short read beat, typed answers with typo and accent tolerance.
* Six rarity tiers: 10, 15, 30, 60, 85 and 100 points, 1,100 maximum.
* Bare surnames resolve to the best-known matching player.
* 180 clubs across 9 tiers, with a "PROMOTED!" banner at each tier boundary.
* Full-time screen with a 4-4-2 pitch, captain's armband for the rarest pick, share text, and a replay of the climb.
* Test aids: three tappable answers per round, and an AUTO XI button.

Not real yet

* Answer lists are from memory, about 10–18 players per question, and unverified against thresholds.
* Pick rates are invented; there is no crowd data.
* Club tables are illustrative, not the current season.
* Sound and the pixel font are wired in, but neither was checked in my test renders (the font fell back to a default there).

Still to build

* A per-season appearance and goal database to generate and validate questions.
* Server-side answer checking so answers never ship to the browser.
* Live pick-rate counting, with the spec's cold-start blend for early players.
* Daily puzzle rotation, including the regional league rotation at tiers 6–9.
* Saved progress per day.

Open questions

* Whether to keep the drop mode at all.
* Whether the "Hipster Trap" tier survives now the era is open.
* How a skipped round should read in a climbing game (currently "no movement").
* Naming and trademark rules from the spec still apply: no broadcaster or sponsor names, no crests or photos.

Source material to carry over

* The mock-up: https://claude.ai/artifact/JEo4114t1LdFdurFZVQ3S6
* The original Gemini master spec (the text file attached earlier in this chat). Its scoring formula, anti-cheat design and tier rotation still stand; its ground cam, descent direction and 2001–2016 limit are superseded by the decisions above.

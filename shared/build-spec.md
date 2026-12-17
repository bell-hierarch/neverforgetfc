---
type: Spec
title: "Build spec: how the game is put together"
description: "Architecture of the real game: data pipeline, question bank, Worker API, D1, scoring, hosting and the build order."
---

# Build spec: how the game is put together

Status: PROPOSED (Claude, 2026-12-17), for James to read and change. It turns the decisions in [decisions.md](decisions.md) and the house rules in [../_config/](../_config/CONTEXT.md) into a build. Where the Gemini master spec rules (scoring formula, anti-cheat, cold start, tier rotation), this page gives a stand-in marked OPEN until the spec is ingested into `../raw/`.

## 1. Shape of the system

Two halves that only meet through a SQL file:

- **Offline, in this repo** (Python, run by an agent or James on any machine): build the player database, generate and check questions, and write each day's puzzle as SQL.
- **Online, on Cloudflare** (one Worker, one D1 database): serve the page, hand out the day's 11 question texts, check each typed answer, count picks and score.

```mermaid
flowchart LR
  subgraph repo["In the repo (offline)"]
    S["Open data<br/>epldata, transfermarkt-datasets,<br/>Wikidata, pageviews"] --> D["01_data<br/>players.sqlite"]
    D --> Q["02_questions<br/>question bank + day SQL"]
  end
  Q -- "wrangler d1 execute --remote" --> DB[("D1 neverforgetfc<br/>players, names, rounds,<br/>answers, picks")]
  subgraph cf["Cloudflare (online)"]
    W["Worker<br/>site/ + /api/*"] --> DB
  end
  B["Browser<br/>site/index.html"] -- "GET /api/day<br/>POST /api/answer" --> W
```

Why this shape: the heavy data work (30+ seasons, thousands of players) never runs on Cloudflare, so the Worker stays small and free-tier, and D1 holds only what a day needs. The full database stays as files anyone can rebuild, so a new model or machine can pick it up from the repo alone.

## 2. Player data (stage 01)

Sources and licences are in the data strategy ([links.md](links.md)); the spine was **DECIDED** by James on 2026-12-17: epldata (MIT) to 2011-12, transfermarkt-datasets (CC0) from 2012-13, Wikidata (CC0) for identity, nationality and aliases, Wikimedia pageviews (CC0) for fame. FBref only for hand spot checks.

Output: `stages/01_data/output/YYYY-MM-DD/players.sqlite` plus `sources.md` and `check.md`, as the [stage contract](../stages/01_data/CONTEXT.md) says. Tables:

| Table | One row per | Key columns |
| --- | --- | --- |
| `player` | player | id, name, wikidata_id, born, nationality, region, fame |
| `player_alias` | name a player answers to | player_id, alias |
| `player_season` | player, club, season | player_id, club, season, apps, goals, position (GK/DF/MF/FW), sub_position (RB, LW...) |
| `club_group` | named group of clubs | group ("big6"), club, from_season, to_season |

- The Big Six is one row set in `club_group`, so every question reads it the same way (OPEN: fixed list or by era, [questionnaire](../setup/questionnaire.md)).
- Fine positions before 2012-13 (about 1,680 players) are filled from a cited source (each player's Wikipedia article, with the link and date kept), never from memory, and marked `position_source = 'inferred'` until a person reviews them. A question that needs a fine position only uses reviewed or sourced rows.
- PROPOSED: the pipeline uses Python with `pandas` and `rdata` (as in the trial scripts). Both are new dependencies and need James's OK before they go in a `requirements.txt`.

## 3. Questions (stage 02)

A question is data, not prose: a position, a rule and a window, written as one JSON object in the bank, from which both the text and the answer query are produced.

```json
{"shirt": 2, "position": "RB", "kind": "apps_outside_group",
 "min_apps": 50, "group": "big6", "from": "1992-93", "to": "1997-98"}
```

- Kinds so far ([game-design.md](../_config/game-design.md)): appearances outside the Big Six in a window, nationality or region, career-long rule. A new kind is one new query function.
- The generator runs the query, keeps the question only if it has at least 30 valid answers (PROPOSED threshold), and sets each answer's **prior**: its expected share before anyone plays, from fame (pageviews) normalised within the answer set.
- A day = 11 questions in shirt order with varied eras and kinds. Days are scheduled ahead as `stages/02_questions/output/YYYY-MM-DD/day.sql` (the D1 rows) and `questions.md` (texts and answer counts only, for review).
- Answer lists live in `players.sqlite` and the day SQL, which stay in git-ignored output folders once the game is live (OPEN: whether the repo is private enough to keep them committed; it is private today).

## 4. Runtime (Worker and D1)

Built in this PR as a working slice: `../worker/api.js`, `../migrations/0001_init.sql`, tested by `npm run smoke` against sample data.

D1 holds runtime tables only: `players`, `player_names` (normalised name keys), `rounds` (the day's 11 texts), `round_answers` (valid player ids with prior and cliché flag) and `picks` (a count per day, shirt and player).

| Endpoint | Gives |
| --- | --- |
| `GET /api/day` | `{day, rounds: [{shirt, position, question}]}`: the latest scheduled day on or before today's UK date. Never answers. |
| `POST /api/answer` `{day, shirt, text, used}` | `hit` with player id, name, share and points; or `used` (already in your XI), `wrong-question` (real player, wrong question), `miss`. Old days are refused. |

- **Matching** is the mock-up's: accents and punctuation ignored, one or two typos forgiven by name length, a bare surname goes to the best-known match. It compares only against that round's answers, so it is cheap.
- **Clock and skips** stay in the browser: a skip or time-out never calls the server and scores 0.
- **One player per XI**: the browser sends the ids it already has (`used`); ids are only learned from correct answers, so nothing leaks.
- **Saved progress**: `localStorage` keyed by day (picks, points, round reached). No accounts, no cookies.

## 5. Scoring and the cold start

Points come from the share of players who gave that answer, using the six tiers in [game-design.md](../_config/game-design.md) (10 to 100, cliché picks capped at 15).

Stand-in formula until the Gemini spec is ingested (OPEN): `share = (picks of this answer + 20 × prior) / (all picks this round + 20)`, counted before your own pick. The first players of the day score on the prior; real counts take over after a few dozen plays. Points are fixed at the moment you answer, so your share card never changes after the fact.

## 6. Abuse and privacy, kept proportionate

- Answers never reach the browser; the API returns only the result of one guess.
- Picks store day, shirt, player and a count. No IP, device id or account (CLAUDE.md hard rules).
- Inputs are capped (60 characters, shirt 1 to 11). OPEN, from the Gemini spec's anti-cheat design: whether to add Cloudflare's free rate-limiting binding so one script cannot skew a day's counts. Not built until the spec or real traffic says it is needed.

## 7. The page

`../site/index.html` stays one self-contained file (no framework, no build step), Teletext look per [look-and-feel.md](../_config/look-and-feel.md), fonts self-hosted.

- Today it is the mock-up with sample answers inside it, labelled on screen. Since 2026-12-17 it matches the claude.ai artifact (A3 home, Jersey 15 self-hosted), with question cards that pop up over the table and an XI that fills up as you play ([look-and-feel.md](../_config/look-and-feel.md)).
- Milestone 3 swaps the in-page `Q` array for `GET /api/day` and the local `findIn` for `POST /api/answer`, and removes every answer and pick rate from the file. Test chips and AUTO XI go, or stay only on preview URLs.
- The league tables (180 clubs, regional rotation at tiers 6 to 9) are not secret, so they ship as static JSON in `site/`. OPEN: their source and the rotation rule (Gemini spec).

## 8. Hosting

- **DECIDED** (James, 2026-12-17): host on a Cloudflare Worker first, not the live domain.
- Worker `neverforgetfc` on the account's workers.dev subdomain: `https://neverforgetfc.james-bell-420.workers.dev`, live since 2026-12-17. Workers Builds deploys `main`; other branches get preview URLs. noindex everywhere (`INDEXABLE` false).
- D1 database `neverforgetfc` (WEUR) was created on 2026-12-17 and has migration 0001 applied; it holds no puzzle yet, so `/api/day` answers 404 until the first real day is loaded.
- Later: move neverforgetfc.com DNS from Namecheap to Cloudflare, add it as a custom domain, then the launch checklist in [stack.md](../_config/stack.md).
- Cost: inside the Workers and D1 free tiers at hobby traffic.

## 9. Knowledge and skills, so any model can carry on

Everything needed to continue is in the repo, in plain markdown, not in any chat:

| What | Where |
| --- | --- |
| Rules and identity | `AGENTS.md`, `CLAUDE.md` (plain markdown, binds every agent) |
| Which files for which task | `CONTEXT.md`, then the stage contract in `stages/NN/CONTEXT.md` |
| Decisions and why | [decisions.md](decisions.md), this spec, `_config/` |
| How to run, test, deploy and load data | [runbook.md](runbook.md) |
| What happened when | [log.md](log.md) |

Skills: procedures that only this game uses live in the stage contracts and the runbook. A procedure graduates to a skill in [hierarch-skills](https://github.com/bell-hierarch/hierarch-skills) only when a second venture needs it (for example, a "load a day into D1" step would not; a generic "daily puzzle on Workers and D1" might). PROPOSED: no new skill yet.

## 10. Build order

| # | Milestone | Done when |
| --- | --- | --- |
| 0 | Architecture slice (this PR) | D1 created, schema applied, API passes `npm run smoke` |
| 1 | Player database | `players.sqlite` for 1992-93 to 2025-26 with `check.md` pass |
| 2 | Question bank | 30 checked days scheduled, each question with 30+ answers |
| 3 | Page on the API | site/ reads `/api/day`, checks via `/api/answer`, holds no answers; saved progress |
| 4 | Hosting live on workers.dev | Workers Builds connected; first real day loaded; played on a phone |
| 5 | Polish and launch | open questions answered, tier renamed, domain moved, launch checklist |

Open questions for James are kept in one place: [../setup/questionnaire.md](../setup/questionnaire.md).

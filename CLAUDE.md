---
type: Guide
title: "Never Forget FC workspace (Layer 0: where am I?)"
---

# Never Forget FC workspace (Layer 0: where am I?)

Any agent, on any platform, starts at [AGENTS.md](AGENTS.md): ICM layers, the Open Knowledge Format, skills and sync. This file holds the rules it points to.

Never Forget FC (neverforgetfc.com) is a daily browser football trivia game in a Teletext page style. Each day you name one obscure Premier League player for each shirt in a 4-4-2, answering 11 constrained questions. The fewer people who would give your answer, the more points it scores, and the higher Never Forget FC climb the English football pyramid. The finished XI is the share token for WhatsApp. Owner: James. It is a for-fun project, not a commercial one (DECIDED, James, 2026-12-17), so keep everything proportionate.

This repo is an [ICM](https://arxiv.org/abs/2603.16021) workspace, set up the same way as the other Hierarch ventures: folders are the agent architecture. Load only what the current task needs. Company-level standards live in [hierarch-knowledge](https://github.com/bell-hierarch/hierarch-knowledge); departures from its platform standard go in [EXCEPTIONS.md](EXCEPTIONS.md).

## Map

| Path | Layer | What it holds |
| --- | --- | --- |
| `CLAUDE.md` | 0 | This file: identity, map, rules |
| `CONTEXT.md` | 1 | Routing: which stage handles which task |
| `stages/NN_name/CONTEXT.md` | 2 | Stage contract: inputs, process, outputs |
| `_config/` | 3 | Stable house rules: game design, look and feel, naming and rights, stack. Index: `_config/CONTEXT.md` |
| `shared/` | 3 | The wiki: decisions, roadmap, links, log. Index: `shared/CONTEXT.md` |
| `raw/` | - | Immutable sources (the handoff brief, the mock-up, the Gemini spec once shared). Read, never edit |
| `stages/*/output/` | 4 | Working artifacts, one folder per run (dated `YYYY-MM-DD`) |
| `site/` | 4 | The game (static HTML/CSS/JS), produced by `03_game`. Fonts in `site/fonts/` |
| `worker/`, `wrangler.jsonc` | - | Cloudflare Worker that serves `site/` (noindex until launch) |
| `scripts/` | - | Workspace checks (`lint_knowledge.py`) and copies of hierarch-skills scripts |
| `setup/` | - | Open questions for James; answer once, then move answers into `_config/` |
| `.claude/settings.json` | - | Loads the Hierarch skills plugin |

## Company rules

The rules every Hierarch repo shares live in one place: [hierarch-knowledge company/venture-rules.md](https://github.com/bell-hierarch/hierarch-knowledge/blob/main/company/venture-rules.md). They cover how to work (the `lean-changes` skill), the core skills, merging, claim status words, secrets, Google Fonts, noindex, Notion Ship and the lean-code check, and they apply here. This file holds only what is specific to Never Forget FC.

## Skills

The core skills are in the company rules. Here:

- **sourced-facts**: every player fact (club, season, appearances, goals, nationality) comes from the player database built in `stages/01_data/`, with its source and the date it was pulled. Memory is not a source.
- **pre-merge-review** rule files: `_config/naming-and-rights.md`, `_config/game-design.md`, `_config/look-and-feel.md`.
- **Design**: the Teletext look is pinned (`_config/look-and-feel.md`). Apply `site-ux`, `design-taste-frontend` and `impeccable` inside that look, never instead of it.
- No industry skills yet.

## Knowledge rules (Karpathy LLM wiki)

`raw/` holds sources, `shared/` and `_config/` are the wiki agents write and keep current, and this file is the schema.

- One subject per page. Short. Link related pages by relative path.
- Facts carry source + date. A search snippet is not a source.

Operations:
- **Ingest** (new source): save it to `raw/YYYY-MM-DD-slug.ext`, read it, tell James the key points, update every page it touches, update the folder's `CONTEXT.md` index, log any decision in `shared/decisions.md`, and add `* **Ingest**: title. What changed.` under today's `## YYYY-MM-DD` heading at the top of `shared/log.md` (Open Knowledge Format, newest first).
- **Query**: start from `shared/CONTEXT.md`, answer with links to pages. If the answer is worth keeping, file it as a page and log `query`.
- **Lint** (after a big ingest): run `python3 scripts/lint_knowledge.py`, then read for contradictions, stale claims and gaps. Fix them, then log `lint`.
- **Ship** (a PR merges): Notion rows as the company rules say, once this venture has Notion tables (OPEN, `shared/links.md`).

## Hard rules (never break)

- **Answers never ship to the browser** in the real game. Only the mock-up (`site/` today) may hold answer lists; it says "MOCK-UP · SAMPLE DATA" on screen.
- **No broadcaster or sponsor names, no club crests, no player photos** (`_config/naming-and-rights.md`).
- **Never invent a player fact or a pick rate** and present it as real. Sample data is labelled sample.
- **No personal data in pick counts**: count answers, not people.

## Checks

```sh
python3 scripts/lint_knowledge.py
python3 scripts/check_lean_code.py --base origin/main
```

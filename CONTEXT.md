---
type: Guide
title: "Routing (Layer 1: where do I go?)"
---

# Routing (Layer 1: where do I go?)

| If the task is... | Go to | Reads |
| --- | --- | --- |
| Find or load player data (squads, appearances, goals, nationality since 1992) | `stages/01_data/` | `_config/naming-and-rights.md` |
| Write, check or schedule the daily 11 questions | `stages/02_questions/` | `_config/game-design.md`, `01_data/output/` |
| Change the game (site, Worker, scoring code) | `stages/03_game/` | `_config/game-design.md`, `_config/look-and-feel.md`, `site/` |
| What is decided, what is next | `shared/decisions.md`, `shared/roadmap.md` | `setup/questionnaire.md` for what is open |
| New source to add (spec, chat, mock-up) | ingest: save to `raw/`, then update `_config/` or `shared/` (rules in `CLAUDE.md`) | `shared/CONTEXT.md` |
| Check the knowledge is healthy | lint: `python3 scripts/lint_knowledge.py` | `shared/log.md` |

Pipeline: `01_data` → `02_questions` → `03_game`. A human reviews each `output/` before the next stage reads it. Edits made there win.

## Shared resources

- `_config/CONTEXT.md`: index of house rules
- `shared/CONTEXT.md`: index of the wiki
- `raw/`: immutable sources

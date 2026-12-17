---
type: Guide
title: "Never Forget FC: start here (any agent)"
description: "Entry point for any AI agent or person, on any platform: where the rules, routing, knowledge and skills live."
---

# Never Forget FC: start here

This file is for every AI agent and person working in this repo, whatever the platform (Claude, Codex, Gemini, Cursor or none). It applies the company standard in [hierarch-knowledge AGENTS.md](https://github.com/bell-hierarch/hierarch-knowledge/blob/main/AGENTS.md), so this repo can move between LLM platforms on its own.

1. Read [CLAUDE.md](CLAUDE.md): who we are, how to work and the rules that never bend. Despite its name it is plain markdown and binds every agent, not only Claude.
2. Open [CONTEXT.md](CONTEXT.md) and load only the row your task needs.

## Layers (ICM)

The repo is laid out as an [ICM](https://arxiv.org/abs/2603.16021) workspace: folders are layers of context. Load the lowest layer that answers the task.

| Layer | What | Here |
| --- | --- | --- |
| 0 | Who we are and how to work | this file, [CLAUDE.md](CLAUDE.md) |
| 1 | Routing: which files for which task | [CONTEXT.md](CONTEXT.md) |
| 2 | How to work inside one folder | `stages/NN_name/CONTEXT.md` (stage contracts: inputs, process, outputs) |
| 3 | Knowledge and sources | [_config/](_config/CONTEXT.md) house rules, [shared/](shared/CONTEXT.md) wiki, [setup/](setup/questionnaire.md) open questions, [EXCEPTIONS.md](EXCEPTIONS.md), [raw/](raw/README.md) sources |
| 4 | Working output | `stages/*/output/` dated runs, `site/` |

## Knowledge format (OKF)

The markdown here follows [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) (OKF) v0.2, as the hub does ([how the two map](https://github.com/bell-hierarch/hierarch-knowledge/blob/main/AGENTS.md#formats)):

- Every `.md` file outside `raw/`, dot-folders, the copied `pre-merge-review.md` skill (kept identical to its source) and site output (`site/`, `stages/*/output/`) starts with frontmatter holding at least `type` (OKF's one required key) and `title`. `log.md` is OKF's reserved history file and has none.
- Pages in `_config/` and `shared/` carry status markers in the text; the hub's full page fields (`id`, `owner`, `reviewed` and the rest) are not adopted yet (OPEN), checked by `python3 scripts/lint_knowledge.py`.
- Claims are marked **DECIDED** (James said so, with date), **PROPOSED** or **OPEN**. Never mark one DECIDED yourself.
- History goes in [shared/log.md](shared/log.md): `## YYYY-MM-DD` headings newest first, one `* **Ingest|Query|Lint|Setup**: title. What changed.` bullet per operation. Sources go unedited in `raw/`.

## Skills

Shared skills live in [hierarch-skills](https://github.com/bell-hierarch/hierarch-skills) in the open [Agent Skills](https://agentskills.io/specification) format: any agent can read a `SKILL.md` as plain instructions. `scripts/pre-merge-review.md` is a copy of the hierarch-skills skill; change a skill there first, then copy it here.

## Sync

When a thread publishes a document about Never Forget FC outside GitHub (a plan, report or memo), export it as markdown to `raw/YYYY-MM-DD-slug.md` with a short header (`type: Source`, `title`, `resource:` the original link) above the unedited body, add a log entry, and open a pull request. Company-level knowledge and Claude project memory sync to [hierarch-knowledge](https://github.com/bell-hierarch/hierarch-knowledge/blob/main/AGENTS.md#operations) instead.

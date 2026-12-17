---
type: Guide
title: "neverforgetfc"
---

# neverforgetfc

Workspace for [neverforgetfc.com](https://neverforgetfc.com): a daily Teletext-style football trivia game. Name an obscure Premier League player for each shirt in a 4-4-2; the rarer your picks, the higher Never Forget FC climb the pyramid.

Start at [CLAUDE.md](CLAUDE.md) (what this is, rules), then [CONTEXT.md](CONTEXT.md) (which stage to use). Structure follows Interpretable Context Methodology (Van Clief & McDermott, arXiv 2603.16021). Knowledge follows Karpathy's LLM wiki pattern: immutable sources in `raw/`, a maintained wiki in `shared/` and `_config/`, checked by `python3 scripts/lint_knowledge.py`. Agent skills come from [hierarch-skills](https://github.com/bell-hierarch/hierarch-skills).

Play the mock-up: `cd site && python3 -m http.server` and open http://localhost:8000, or `npx wrangler dev` to run it as deployed. How the real game is built: [shared/build-spec.md](shared/build-spec.md); commands: [shared/runbook.md](shared/runbook.md).

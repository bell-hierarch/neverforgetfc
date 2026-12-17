---
type: Reference
title: "Open questions for James"
---

# Open questions for James

Status: OPEN. Answer once; the answer then moves into `_config/` and `shared/decisions.md`.

## Needed to carry on

1. **The Gemini master spec.** It was attached in the ideation chat and has not reached this repo. Its scoring formula, anti-cheat design, cold-start blend, tier rotation and naming rules still stand, so please share the text file; it goes to `raw/` unchanged.
2. **Notion.** Other ventures have a Notion page with a Changelog and a Decision log, updated on each merge. Recommended: skip it for this for-fun venture and keep `shared/decisions.md` and `shared/log.md` as the record.

## From the build spec (2026-12-17)

7. **Workers Builds.** Connect the repo in the Cloudflare dashboard (steps in `../shared/runbook.md`, Deploys) so `main` is served at neverforgetfc.james-bell-420.workers.dev. It needs your GitHub sign-in, so only you can do it.
8. **Python data libraries.** The player pipeline needs `pandas` and `rdata` (used in the trial). OK to add them as the repo's first Python dependencies?
9. **Cold-start weight.** Until the Gemini spec arrives, early players score on a fame-based guess weighted as 20 players. Fine as a stand-in?

## From the brief

3. **Drop mode.** Keep the downward "drop" toggle at all? Recommended: remove it, since climbing is decided.
4. **Hipster Trap tier.** Does the 15-point cliché tier survive now the era is open?
5. **Skipped round.** How should a skip read in a climbing game? Today it says "no movement".
6. **Naming.** The 30-point tier is named after a BBC programme, which the no-broadcaster rule forbids. Pick a new name. Also confirm "Teletext" and "P302 FOOTYTEXT" are fine as a look and header.

---
type: Guide
title: "Runbook: run, test, deploy and load data"
description: "Commands for any agent or person on any machine: local play, API test, D1 migrations, loading a day, deploys."
---

# Runbook: run, test, deploy and load data

Status: PROPOSED (Claude, 2026-12-17). Commands only; the why is in [build-spec.md](build-spec.md). Needs Node 22 and `npm ci` once. Commands that touch the live database (`--remote`) need Cloudflare credentials: either `npx wrangler login` on James's machine, or the Cloudflare connector in a Claude session (D1 query endpoint).

## Local

| Task | Command |
| --- | --- |
| Play the mock-up | `npx wrangler dev`, then open http://localhost:8787 |
| Test the API on sample data | `npm run smoke` (applies migrations and `scripts/sample_seed.sql` to the local database, starts the Worker, checks every answer result) |
| Look at the local database | `npx wrangler d1 execute neverforgetfc --local --command "SELECT * FROM rounds"` |
| Knowledge and build checks | `npm run check` |
| Lean-code check | `python3 scripts/check_lean_code.py --base origin/main` |

The sample seed is labelled SAMPLE and is for the local database only. Never run it with `--remote`.

Gotcha: `compatibility_date` in `wrangler.jsonc` must not be newer than the date the installed wrangler's runtime supports, or `wrangler dev` refuses to start (the build check still passes). Raise it only together with a wrangler upgrade.

## Database changes

1. Add the next numbered file in `migrations/` (`0002_what.sql`). Never edit an applied one.
2. Test locally: `npx wrangler d1 migrations apply neverforgetfc --local`, then `npm run smoke`.
3. After the PR merges: `npx wrangler d1 migrations apply neverforgetfc --remote`. Through the connector instead, run the file's SQL on database `d48f3ade-d860-4163-a366-72e0634c930c` and add its name to `d1_migrations`.

## Loading puzzle days

1. Stage 02 writes `stages/02_questions/output/YYYY-MM-DD/day.sql` for each day; a person reviews `questions.md` first.
2. `npx wrangler d1 execute neverforgetfc --remote --file <that day.sql>`.
3. Check: `curl https://neverforgetfc.james-bell-420.workers.dev/api/day` shows the day.

## Deploys

- Workers Builds deploys `main` to production and gives every other branch a preview URL. Nothing to run by hand.
- Set up on 2026-12-17 through the Cloudflare API (connector): Worker `neverforgetfc`, repo `bell-hierarch/neverforgetfc`, deploy command `npx wrangler deploy` on `main`, `npx wrangler preview` for other branches, the account's shared build token. Build status and logs: Cloudflare dashboard, Workers & Pages, neverforgetfc, Deployments.
- noindex stays on until James signs off the launch ([stack.md](../_config/stack.md)).

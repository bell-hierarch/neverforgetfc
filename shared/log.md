# Log

Update history in [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md): newest date first, one bullet per operation, `* **Ingest|Query|Lint|Setup**: title. What changed.` Add new entries at the top of their date.

## 2026-12-17

* **Setup**: Workers Builds connected. At James's request, created the Worker `neverforgetfc` and its Workers Builds link to this repo through the Cloudflare API. First build of `main` succeeded; the mock-up is served at neverforgetfc.james-bell-420.workers.dev with noindex, and `/api/day` answers "no puzzle yet". Runbook, links and questionnaire updated.
* **Setup**: Build spec and architecture slice. Added `shared/build-spec.md` (data pipeline, question format, Worker API, D1, scoring stand-in, hosting, build order) and `shared/runbook.md`. Created the D1 database `neverforgetfc` and applied `migrations/0001_init.sql`; added `/api/day` and `/api/answer` (`worker/api.js`) with a sample seed and `npm run smoke`. Lowered `compatibility_date` to 2026-10-30 so `wrangler dev` runs. Updated stack, stage contracts, roadmap, decisions (hosting, data spine) and the questionnaire. Written by Claude, not checked by the owner.
* **Ingest**: Handoff brief and mock-up. Saved James's handoff brief and the mock-up HTML to `raw/` unchanged. Decisions went to `shared/decisions.md`, `_config/game-design.md`, `_config/look-and-feel.md` and `_config/naming-and-rights.md`; the still-to-build list to `shared/roadmap.md`; open questions to `setup/questionnaire.md`. The mock-up was copied to `site/index.html` with VT323 self-hosted instead of linked from Google Fonts, and a noindex tag. Written by Claude, not checked by the owner.
* **Setup**: Workspace created. ICM structure copied from PropTakes (stages, `_config/`, `shared/`, `raw/`, lint, check and ai-review workflows, copies of the hierarch-skills scripts), Hierarch skills plugin enabled, noindex Worker added. No affiliate links (`EXCEPTIONS.md`).

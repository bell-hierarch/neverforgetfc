---
name: pre-merge-review
description: Use before opening or updating any PR in a Hierarch Group repo: a fresh-context review of compliance, data quality, UX and leanness that returns pass or fail per rule.
---

# Pre-merge review

The builder and the checker must not be the same context. Before opening a PR, run this review in a **fresh subagent** that sees only the diff, the repo's rule files and the rendered pages, not the conversation that produced the change. The reviewer reads and reports; it never edits, pushes or merges.

## Step 1: run the free checks first

Run the repo's own check command from its CLAUDE.md (build, `--check`, unit tests, JSON validation). If anything fails, stop: fix it before spending tokens on review. Then run `/simplify` on your own diff and the repo's lean-code check (see the lean-changes skill, step 4).

## Step 2: start the reviewer

Give the subagent: the diff (`git diff origin/main...HEAD`), the PR description (with its `Modern Web Guidance` line; the reviewer can `retrieve` those guides), the repo's CLAUDE.md, and the rule files listed below for that repo. For a change to a logged-in portal, also give it the `portal-design` skill. Tell it to report, not fix.

| Repo | Rule files to load |
| --- | --- |
| citeodds | `reference/safer-gambling.md`, `reference/independence.md`, `reference/method.md`, `reference/brand.md` |
| betsifter | `reference/safer-gambling.md`, `reference/independence.md`, `reference/method.md`, `reference/brand.md`, `reference/schema.md` if the offer schema changed |
| riptakes | `_config/compliance.md`, `_config/rating-method.md`, `_config/voice.md` |
| proptakes | `_config/compliance.md`, `_config/rating-method.md`, `_config/voice.md`, `EXCEPTIONS.md` |
| Shopperless | `CLAUDE.md` rules, the touched folder's `CONTEXT.md`, `ARCHITECTURE.md` if hosting or data changed |
| hierarch-security-site | `site/trust.md`, `EXCEPTIONS.md`, `site/privacy.md` |
| orcoro | `CLAUDE.md` rules (noindex until launch, no Google Fonts), `brand/brand.md`, `ARCHITECTURE.md` if hosting changed |
| sepfield | `CLAUDE.md` rules (noindex until launch, no Google Fonts), `EXCEPTIONS.md` |
| Hierosi | `README.md`, `docs/METHOD.md`; the UX check also runs `npm run e2e`, which includes an accessibility check |
| offlinery | `_config/compliance.md`, `_config/catalogue-rules.md`, `EXCEPTIONS.md`, `ARCHITECTURE.md` if hosting or data changed. As a shop it is also checked for prices shown with VAT, delivery costs before checkout, plain returns wording, and no urgency or scarcity apps |

## Step 3: the reviewer checks four things

**Compliance**
- Age gates, region limits and help lines intact (gambling and rip sites).
- No "investing", "income" or "make money" framing (prop sites: a challenge is a paid evaluation, and reviews are not trading advice).
- Affiliate disclosure present; no score, tier or placement influenced by commission; paid links only where the repo allows them.
- Trust centre and privacy promises still true (no new cookie, tracker, form, third-party script or stored data without updating the trust page and EXCEPTIONS.md in the same PR).
- Any chatbot or AI-generated content is disclosed (EU AI Act Article 50).
- No negative naming of a person or breaker, no invented quotes.

**Data quality** (apply the sourced-facts skill)
- Every new or changed fact has a source URL and checked date, and nothing is past its recheck window.
- Scores and tiers come from the build, not typed by hand.
- Sample data is still labelled as sample.

**UX** (apply the site-ux skill: open the built page in a browser, Playwright is fine)
- Screenshot at 360px and 1280px wide, light and dark where the site has both. No horizontal scroll, clipped text or overlapping elements.
- The honest-design rules in site-ux section 2 (dates and method link by every score, paid links labelled and styled like unpaid ones, no pressure tactics, 18+ check and help lines intact). A failure here counts as a compliance failure.
- The usability baseline in site-ux section 3: contrast, 44px tap targets, keyboard and focus, headings in order, labels and alt text, reduced motion.
- The change looks like the rest of the site (fonts, spacing, brand file).
- On a logged-in portal: no AI tells from the `portal-design` skill, section 2, unless the PR says why.
- Front-end code follows the guides named in the PR's `Modern Web Guidance` line and the browser support policy in the `modern-web` skill (newer features feature-detected, no new polyfill or package).

**Leanness** (apply the lean-changes skill)
- Every changed file and line traces to the task; no unrelated reformatting, renaming or "tidying".
- No new dependency, framework or service, or PR over about 400 code lines, unless the PR says why and James agreed.
- A new dependency, service or outside host carries a `PQ check:` line from the lean-changes skill, section 5; a blocker verdict means the PR waits for James.
- A rewrite of an existing file says why in the PR and is judged by the ai-review second opinion instead of James: flag it if the reason is weak or the result is not simpler than what it replaced.
- Nothing copied that already exists in the repo; no new option, layer or helper used only once.
- Code the change made unused is removed; older dead code is only mentioned, not deleted.
- Errors are not swallowed: bad data stops the build with a clear message.
- Any lean-code check warnings are fixed or explained in the PR description.
- A change that could break something beyond its diff names the one fact it is safe because of and how far that is proven (lean-changes, section 4). Flag levels 1 and 2 as unproven, and level 3 when a level 4 test would have been cheap; suggest the cheapest test that would prove it.

## Step 4: report

Return one table: rule | pass or fail | evidence (file:line or screenshot) | fix suggested. Put failures first.

- Any compliance failure: fix it before opening the PR.
- Data, UX or leanness failures: fix them, or list them in the PR description as known issues for James.
- Summarise the result in one line in the PR description: "Pre-merge review: N checks, all pass" or the failures left open.

## Step 5: merge or hand over

A clean PR merges without asking James (DECIDED by James, 9 Dec 2026, for every repo; hierarch-knowledge `decisions/2026-12-09-merge-rule.md`). Clean means: the free checks and this review pass with no compliance failure, there is no conflict, and nothing in it needs his decision.

Leave it open for James, and say why in one line, when it has a failing check, a conflict that needs judgement, or a decision of his: pricing or positioning; anything published under his name before he signs it off; a new dependency, framework or paid service; a change over about 400 code lines; closing or deleting anything other than a merged branch. Also hold a high-risk PR even when it is clean (DECIDED by James, 11 Dec 2026; hierarch-knowledge `decisions/2026-12-11-high-risk-prs.md`): a change to a rating or scoring method, or a score, tier or ranking moved by hand; removing or rewording safer-gambling, age-gate, help-line, disclosure, sample-label, privacy or terms copy; anything touching noindex or crawler rules; deleting published content. Put `Waits for James: <which item>` at the top of the PR body and assign James. A conflict only in rebuilt output is mechanical: merge the default branch, rebuild from source, run the checks, then merge.

On a failing check or conflict, fix and retry; after three failed tries, stop and tell James what blocks it (James, 27 Nov 2026, OddsCited). Launching a site, flipping noindex, and changes to DNS, Cloudflare settings or crawler rules are always his decision.

This review helps James; it never replaces his decisions.

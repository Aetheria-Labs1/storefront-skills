---
name: ab-test
description: Plan, build and evaluate Lexsis A/B tests and per-ad personalization, and keep the store's landing-page memory (pages.md). Carries out an approved /plan-campaign plan (segments by ad_url or UTM rule, tests) and picks the method - Lexsis vs Shopify page, Lexsis vs Lexsis, template, in-audience test or segment holdout. Use for experiments, ad-to-page routing and segments, not ordinary page editing.
---

# Test, Personalize and Remember Landing Pages

Start every run with the store's page memory: read
`work/storefront/stores/<workspace-id>/<store-id>/pages.md` and
`references/page-portfolio.md`. Check it against live state (page versions,
`page_audiences_get`, running tests), correct any drift, and know why each
page exists, what may change on it and what it has proven before proposing
anything. Write the outcome back to `pages.md` in the same turn as every
publish, segment draft save, segment publish or restore, test start, stop
or refresh, and user decision.

When the user brings a batch of ads and there is no approved plan, run
`/plan-campaign` first. With a `campaign-plan.md` marked
`CAMPAIGN_PLAN_APPROVED`, carry out its segment and test rows: save the
segments as a draft (steps 4 and 5 of "Ad batches" in
`references/page-portfolio.md`), QA the draft on its preview links, give the
user the preview links, publish the segments only after explicit approval,
set up the tests below, check each live link, and return the paste-ready ad
name and link table. Mark a segment row `live` in `pages.md` only after its
publish.

Read `references/ab-testing.md` and
`references/consumer-behavior-cro.md`. Read `references/segments.md` when the
test is for one audience or the page has segments.
After any publish of a page that carries segments, re-anchor stale patches
("Re-anchoring patches after a publish" in `references/segments.md`) and
recheck every segment link live (`references/anti-patterns/page-build-lessons.md`
PL13).

For offer, positioning, or pricing hypotheses, also read
`references/offers/offer-strategy.md`. Separate an actual price change from a
presentation test; confirm the purchase flow can honor each arm's terms before
building price challengers.

Use the host's available browser capability to inspect the supplied URL at
desktop and mobile widths. For Lexsis state, use
`lexsis_pages.find`, `lexsis_pages.get`, `lexsis_pages.edit_context`,
`lexsis_pages.source`, `lexsis_pages.compile`, `lexsis_pages.integrity`,
`lexsis_analytics.page`, `lexsis_analytics.experiment` (both take `period`
or `from`/`to`), `lexsis_analytics.overview` and `lexsis_analytics.signals`
(what to test, and the store-wide trend a result is read against),
`lexsis_workspace.credits`, `lexsis_drafts.page_duplicate`,
`lexsis_build.push_token` with `npx @lexsis/cli pull`/`diff`/`push` (CLI
mode, the default) or `lexsis_build.get`/`patch`/`commit`/`diff` inline,
`lexsis_drafts.page_split_create` and `lexsis_drafts.page_split_update`
(Shopify-page, whole-page and product/collection template tests),
`lexsis_pages.page_audiences_get`, `lexsis_pages.page_audiences_history`,
`lexsis_drafts.page_audiences_set`, `lexsis_drafts.page_audiences_clear`,
`lexsis_drafts.page_audiences_discard` and `lexsis_analytics.page_segments`
(audiences, segment drafts and their preview links, holdout and results),
`lexsis_analytics.page_split_get`, `lexsis_analytics.page_split_list`,
`lexsis_drafts.page_split_prepare` (freeze and render the arms of a draft
test), and `lexsis_drafts.experiment_create` (legacy blueprint variants). Bring
a running test's arms up to date with `lexsis_live_ops.experiment_refresh` only
after explicit approval.

Use `lexsis_live_ops.page_split_control` (start, pause, resume, stop, winner),
`lexsis_live_ops.publish` and `lexsis_live_ops.scale_winner` only after
explicit approval that names the test and the step.

Segments are built as a draft. `lexsis_drafts.page_audiences_set` saves a
draft that no visitor sees. Read `draft.warnings`, give the user
`draft.preview_links` and `draft.default_preview_url` to review on a phone
and on desktop, and wait. Use `lexsis_live_ops.page_audiences_publish` (with
the reviewed `draft.revision_id` as `expected_revision`) and
`lexsis_live_ops.page_audiences_restore` only after explicit approval that
names the page. Every save makes a new `draft.revision_id` and new preview
links, and ends the earlier ones: after any re-save, share the new links and
ask for approval again. Hand out live `segment_links` only after the publish. Steps,
errors and the server-rendered copy rule are in `references/segments.md`.

Follow `references/ab-testing.md`:

1. Complete the intake: hypothesis, what is compared, who is in the test,
   where the traffic comes from, metric and a traffic check. Ask for anything
   missing.
2. Choose the method from the Choose the Method table, tell the user which
   one and why, and wait for agreement. A segment holdout or plain
   personalization continues in `references/segments.md`, not below.
3. Open and visually inspect the control URL: a Lexsis page, a custom-domain
   page, or the store's own Shopify page for a Lexsis vs Shopify page test.
4. Resolve every Lexsis arm to an editable page and current source.
5. Write and approve one focused `ab-test-plan.md`.
6. If a new challenger page is needed: confirm duplicate credits, build it
   locally (isolated sub-agents when available), then compile, duplicate,
   apply and verify it.
7. Create the draft experiment only after variant approval, with the
   method's arguments and the goal the user chose: conversion rate (`cvr`)
   or revenue per visitor (`rpv`).
8. Prepare the draft and wait until it is ready.
9. Ask for approval to send live traffic, then start the test and report
   every checked URL.

Default to one control and one challenger. Do not use `page_variation`, do not
let sub-agents perform paid or remote writes, and do not publish or start live
traffic merely because the user approved the test plan.

Return the routing table when ads were routed, the `pages.md` changes, the chosen method, the control URL and page id (or theme path), plan path, variant source and preview
paths, remote page ids, experiment id, goal metric, current state, the live
URLs once started, and remaining evaluation steps.

---
name: ab-test
description: Plan, build and evaluate a Lexsis A/B test. Starts from the hypothesis and what is compared, then picks the right method - Lexsis page vs the store's Shopify page, Lexsis vs Lexsis on a shareable link, product or collection template tests, a test inside one audience, or a segment holdout. Use for storefront experimentation, not ordinary page editing.
---

# Create or Evaluate an A/B Test

Read `references/ab-testing.md` and
`references/consumer-behavior-cro.md`. Read `references/segments.md` when the
test is for one audience or the page has segments.

For offer, positioning, or pricing hypotheses, also read
`references/offers/offer-strategy.md`. Separate an actual price change from a
presentation test; confirm the purchase flow can honor each arm's terms before
building price challengers.

Use the host's available browser capability to inspect the supplied URL at
desktop and mobile widths. For Lexsis state, use
`lexsis_pages.find`, `lexsis_pages.get`, `lexsis_pages.edit_context`,
`lexsis_pages.source`, `lexsis_pages.compile`, `lexsis_pages.integrity`,
`lexsis_analytics.page`, `lexsis_analytics.experiment`,
`lexsis_workspace.credits`, `lexsis_drafts.page_duplicate`,
`lexsis_build.push_token` with `npx @lexsis/cli pull`/`diff`/`push` (CLI
mode, the default) or `lexsis_build.get`/`patch`/`commit`/`diff` inline,
`lexsis_drafts.page_split_create` and `lexsis_drafts.page_split_update`
(Shopify-page, whole-page and product/collection template tests),
`lexsis_pages.page_audiences_get`, `lexsis_drafts.page_audiences_set` and
`lexsis_analytics.page_segments` (audiences, segment holdout and results), `lexsis_analytics.page_split_get`, `lexsis_analytics.page_split_list`,
`lexsis_drafts.page_split_prepare` (freeze and render the arms of a draft
test), and `lexsis_drafts.experiment_create` (legacy blueprint variants). Bring
a running test's arms up to date with `lexsis_live_ops.experiment_refresh` only
after explicit approval.

Use `lexsis_live_ops.page_split_control` (start, pause, resume, stop, winner),
`lexsis_live_ops.publish` and `lexsis_live_ops.scale_winner` only after
explicit approval that names the test and the step.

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

Return the chosen method, the control URL and page id (or theme path), plan path, variant source and preview
paths, remote page ids, experiment id, goal metric, current state, the live
URLs once started, and remaining evaluation steps.

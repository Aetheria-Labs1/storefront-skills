---
name: full-funnel-analysis
description: Analyze every live Lexsis page in a workspace that gets traffic (standalone pages, A/B test arms, template pages), find what works and what leaks on each, then turn the findings into approved improvements on the same pages without changing the URLs ads point to. Use when asked to analyze pages, drop-offs, conversion or orders for a brand. Not for building a new page or a new test.
---

# Full-Funnel Analysis

Work across the whole workspace, not one page. The job has two halves: find
where the money comes from and where it leaks, then fix the leaks on the pages
that already receive traffic. Brand-agnostic.

Read `references/analytics.md` and `references/evidence-led-cro.md` before
Step 1. Read `references/consumer-behavior-cro.md` before Step 4,
`references/page-editing.md` before Step 6, and `references/ab-testing.md`
before touching any page that is an arm of a running test.

Resolve unfamiliar or newly available arguments through exact router/action
discovery (`lexsis_discover`). Run independent reads together with
`lexsis_batch`. Use the host's browser capability for Steps 3 and 6.

Default window: the last 30 days. State the window in every table.

## Step 1 - Find every page that gets traffic

Read `lexsis_pages.list` (published pages), `lexsis_analytics.page_split_list`
(running tests) and `lexsis_analytics.overview` for the window (totals
against the previous period and the top pages by revenue).

Keep every page or arm with real sessions in the window. For each, record:

- URL(s), whether it is a standalone page, a test arm or a template page, and
  its live or pinned version;
- sessions, orders and revenue;
- traffic sources, meaning which ads or creatives send people there:
  `lexsis_analytics.breakdown` with `dimension` `source`, `campaign` and
  `utm_content` for the workspace, and with `page_id` (or
  `lexsis_analytics.page_attribution`) for one page.
  `lexsis_analytics.attribution` with `group_by: "channel"` gives revenue by
  channel and does not group by UTM. Treat `low_sample` rows as early signals.

Flag pages with traffic and no orders, and ads pointing at pages that do not
match their angle.

## Step 2 - Pull the full funnel per page

- `lexsis_analytics.page_funnel`: visitors -> CTA click -> add to cart ->
  checkout -> order, with the rate at each step.
- `lexsis_analytics.page_orders` and `lexsis_analytics.page_attribution`:
  orders by creative, AOV, and which variants and packs people buy.
- `lexsis_analytics.page`: section-level scroll reach and clicks, sticky-bar
  views and clicks, page vitals (LCP p75, CLS) and the mobile vs desktop split,
  wherever the response carries them.
- Test arms: `lexsis_analytics.experiment` and
  `lexsis_analytics.experiment_orders` for CVR, RPV, AOV, probability to beat
  and the SRM check.
- Template pages: the `resource`, `resource_funnel`, `resource_attribution`,
  `resource_orders` and `resource_vitals` actions.
- Cart step: `lexsis_analytics.cart` (with `page_id`) for its three-stage
  funnel (added, checkout started, purchased), the abandonment rates, and which cart
  offers get clicks and orders.
- Checkout step: `lexsis_analytics.checkouts` (with `page_id` or
  `lexsis_only`) for open and recovered checkouts and the recovery rate.
  Totals only.
- `lexsis_analytics.signals` for CVR anomalies and page speed across pages.
- Infer checkout fees (shipping, COD) from order totals against item prices.

Report a missing signal as missing. Do not fill a gap with an estimate.
`overview`, `breakdown`, `signals`, `cart` and `checkouts` exist only on
servers that list them; the fallback is in
`references/lexsis-mcp-contract.md`.

## Step 3 - See each page as a visitor

Open every page at 375x812 and record:

- the Add to cart position against the fold, the header height and the hero
  image size;
- whether the main offer is preselected and highlighted, and how clear the
  pack picker is;
- whether the sticky bar shows, whether the mobile menu works, and the price
  against the free-delivery threshold;
- whether the first screen matches the promise of the ads that send traffic
  to it.

A test link assigns one arm per visitor and keeps it. To see every arm, load
the link as several fresh visitors (cleared cookies).

## Step 4 - Insights: what works and what leaks

Per page: the biggest drop-off stage, with numbers and the estimated lost
orders and revenue.

Across pages, compare winners with losers to find patterns, for example:

- Add to cart on the first screen against below it;
- a preselected low-price offer against a higher bundle;
- proof placed high against low;
- sticky bar seen against not seen;
- an offer stack against a simple layout.

Creative to page match: which creatives convert on which page, and which ads
send traffic to the wrong page.

Product and offer insights: which packs and prices people actually buy, where
AOV comes from, and where fees at checkout kill orders.

Separate insights backed by enough data from early signals, and label each one.

## Step 5 - Turn insights into improvements

For each page, list the fixes ranked by expected revenue impact. Each fix has:

- the insight behind it (for example "page X converts 2x with Add to cart
  above the fold, so move it up on Y and Z");
- the exact change;
- the pages it applies to.

Carry what wins on one page over to similar pages.

- Pages in a running A/B test: change only the arm being tested, keep a real
  control, and refresh the test after publishing.
- Standalone pages: edit and publish directly.
- Brand-side asks go in a separate list with a draft message: shipping and COD
  fees, Shopify settings, ad URLs, creative changes.

Show mobile previews and wait for approval before any publish.

## Step 6 - Apply, refresh, verify

1. Edit with `lexsis_drafts.page_update_section` or `lexsis_drafts.page_patch`.
   For larger edits follow `references/page-editing.md`.
2. Publish with `lexsis_live_ops.publish`, after explicit approval.
3. For test arms, run `lexsis_live_ops.experiment_refresh`: `status`, then
   `start`, then `status` until the refresh is ready, then `apply`. Confirm each
   arm's pinned version with `lexsis_analytics.page_split_get`.
4. Verify on the real store URLs at 375x812:
   - test links: 6 to 10 fresh visitors (cleared cookies, loaded in an iframe)
     to confirm both arms and the new versions;
   - standalone pages: a direct load.
5. Record the change time for each page, so later readouts compare before
   with after.
6. Update each page's block in the store's `pages.md`
   (`references/page-portfolio.md`): proof status, CVR or RPV with the window,
   and what changed.

## Guardrails

- Never change the URLs ads point to. Improve the pages behind them.
- Never call `lexsis_live_ops.scale_winner` unless the brand has explicitly
  decided to end a test and send all traffic to one arm. Use
  `lexsis_analytics.experiment` to check a winner.
- Never stop or complete a test to pick up new page versions. Use
  `lexsis_live_ops.experiment_refresh`. A completed test cannot be restarted
  from the app. If one ends by mistake, stop and report it with the experiment
  id.
- Publishing, refresh, rollback and any live-traffic change need explicit user
  approval.
- Do not touch the brand's Shopify settings, products, prices or ads without
  the brand's approval.
- Section scripts use `section.querySelector`, not `document.getElementById`.
  Every class needs a CSS rule. `StickyBar` `showAfter` needs a CSS selector.

## Output

1. A one-paragraph summary: where the money comes from and where it leaks.
2. A table of every live page: traffic, orders, CVR, RPV, AOV, top creatives
   and the biggest drop-off.
3. Cross-page insights: what is working, what is leaking, creative to page
   match, and product and offer patterns.
4. A ranked improvement plan per page, each fix with its evidence, change and
   expected impact.
5. Changes applied: page versions, publish and refresh times, and verification
   results.
6. Brand-side asks, with a draft message.
7. A readout plan: when to re-check each page and which metric decides (RPV,
   then CVR, then AOV).

Save the report as a project note:
`<brand>/full-funnel-analysis-<date>.md`.
